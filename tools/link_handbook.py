"""Turn a fresh FigCraft PDF into the linked Kozu handbook. Requires pypdf 6."""
import argparse
import json
import zipfile
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from pypdf.generic import Fit, NameObject, TextStringObject

from verify_system import ROOT, navigation, read_json


def pad_frost_edges(page, handled):
    """Avoid dark fringes when PDF viewers downsample color and alpha separately."""
    for ref in page["/Resources"].get("/XObject", {}).values():
        image = ref.get_object()
        if ref.idnum in handled or "/SMask" not in image:
            continue
        handled.add(ref.idnum)
        if (image.get("/ColorSpace") != "/DeviceRGB" or image.get("/BitsPerComponent") != 8
                or image.get("/Filter") != "/FlateDecode"):
            continue
        alpha = image["/SMask"].get_data()
        width, height = image["/Width"], image["/Height"]
        if len(alpha) != width * height or 0 not in alpha or 255 not in alpha:
            continue
        # Fill only fully transparent margins. Preserve the mask and every visible sample.
        rgb = bytearray(image.get_data())
        assert len(rgb) == 3 * len(alpha)
        for row in range(0, len(alpha), width):
            start, end = row, row + width
            left = width - len(alpha[start:end].lstrip(b"\x00"))
            if left == width:
                continue
            right = width - len(alpha[start:end].rstrip(b"\x00"))
            if left:
                i = (start + left) * 3
                rgb[start * 3:i] = rgb[i:i + 3] * left
            if right:
                j = (end - right) * 3
                rgb[j:end * 3] = rgb[j - 3:j] * right
        image.set_data(bytes(rgb))


def build(source, target):
    if source.resolve() == target.resolve():
        raise ValueError("Choose a separate output path to preserve the original export.")
    qa = read_json("Design QA.json")
    boards = qa["artboards"]
    pages = {b["id"]: i for i, b in enumerate(boards)}
    reader = PdfReader(source)
    assert len(reader.pages) == len(pages)
    assert not any(p.get("/Annots") for p in reader.pages), "Start with an unlinked export."
    writer = PdfWriter()
    writer.append_pages_from_reader(reader)
    writer.add_metadata({"/Title": "Kozu Universal UI Kit", "/Author": "Kozu Group",
                         "/Subject": "Components, foundations and application layouts"})
    writer.add_outline_item("Contents", len(boards) - 1, fit=Fit.fit(), bold=True)
    chapters, handled = {}, set()
    for i, (board, page) in enumerate(zip(boards, writer.pages)):
        assert (page.mediabox.width, page.mediabox.height) == (board["width"], board["height"]), i
        pad_frost_edges(page, handled)
        section = board["page"]
        if section not in chapters:
            chapters[section] = writer.add_outline_item(section, i, fit=Fit.fit(), bold=True, is_open=False)
        writer.add_outline_item(f'{i + 1:02d}   {board["title"]}', i,
                                parent=chapters[section], fit=Fit.fit())
    with zipfile.ZipFile(ROOT / "Kozu Universal UI Kit.figcraft") as archive:
        doc = json.loads(archive.read("document.json"))
    nodes = {int(key): value for key, value in doc["nodes"].items()}
    links = list(navigation(nodes, boards, read_json("Kozu.tokens.json")))
    for src, _, (x, y, right, bottom), dest in links:
        h = boards[pages[src]]["height"]
        annotation = Link(rect=(x, h - bottom, right, h - y), border=[0, 0, 0],
                          target_page_index=pages[dest], fit=Fit.fit())
        annotation[NameObject("/Contents")] = TextStringObject(boards[pages[dest]]["title"])
        writer.add_annotation(pages[src], annotation)
    assert len(links) == qa["counts"]["navigationLinks"]
    writer.write(target)
    result = PdfReader(target)
    assert len(result.pages) == len(boards)
    ref_page = {p.indirect_reference.idnum: i for i, p in enumerate(result.pages)}
    found = []
    for i, page in enumerate(result.pages):
        for ref in page.get("/Annots", []):
            item = ref.get_object()
            assert item["/Subtype"] == "/Link"
            found.append((i, ref_page[item["/Dest"][0].idnum]))
    assert found == [(pages[src], pages[dst]) for src, _, _, dst in links]
    assert len(chapters) == qa["counts"]["pages"]
    print(f"Linked {len(boards)} pages in {len(chapters)} chapters with {len(found)} internal links.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.export, args.output)
