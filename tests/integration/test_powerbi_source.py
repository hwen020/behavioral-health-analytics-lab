import csv
import json
import re
from itertools import combinations

from src.paths import CURATED, ROOT


def test_powerbi_partitions_bind_to_curated_csv_headers():
    model = ROOT / "powerbi/project/BehavioralHealth.SemanticModel/definition"
    expressions = (model / "expressions.tmdl").read_text(encoding="utf-8")
    assert "expression LoadCuratedCsv =" in expressions
    assert "Table.PromoteHeaders(" in expressions
    tables = sorted((model / "tables").glob("*.tmdl"))
    assert len(tables) == 12
    for table in tables:
        definition = table.read_text(encoding="utf-8")
        binding = re.search(r'LoadCuratedCsv\("([^"]+\.csv)"\)', definition)
        columns = set(re.findall(r"sourceColumn: (\w+)", definition))
        if binding:
            with (CURATED / binding.group(1)).open(encoding="utf-8", newline="") as stream:
                headers = set(next(csv.reader(stream)))
            assert columns and columns <= headers, (table.name, columns - headers)
        else:
            artifact = CURATED / "cms_geographic_variation_2024.json"
            assert table.stem == "FactMedicareUtilization" and artifact.name in definition
            rows = json.loads(artifact.read_text(encoding="utf-8-sig"))["rows"]
            assert len(rows) == 2 and all(columns and columns <= row.keys() for row in rows)


def test_report_pages_bind_to_model_fields():
    project = ROOT / "powerbi/project"
    pages = project / "BehavioralHealth.Report/definition/pages"
    model = project / "BehavioralHealth.SemanticModel/definition/tables"
    metadata = json.loads((pages / "pages.json").read_text(encoding="utf-8"))
    page_order = metadata["pageOrder"]
    assert len(set(page_order)) == len(page_order) == 10
    assert set(page_order) == {page.parent.name for page in pages.glob("*/page.json")}
    assert metadata["activePageName"] == page_order[0]
    for page_id in page_order:
        page_dir = pages / page_id
        page = json.loads((page_dir / "page.json").read_text(encoding="utf-8"))
        assert page["name"] == page_id
        visuals = list(page_dir.glob("visuals/*/visual.json"))
        assert visuals, page_id
        positions = []
        for file in visuals:
            visual = json.loads(file.read_text(encoding="utf-8"))
            assert visual["name"] == file.parent.name
            position = visual["position"]
            positions.append(position)
            assert 0 <= position["x"] < position["x"] + position["width"] <= page["width"]
            assert 0 <= position["y"] < position["y"] + position["height"] <= page["height"]
            query = visual["visual"].get("query", {})
            for role in query.get("queryState", {}).values():
                for projection in role["projections"]:
                    (kind, field), = projection["field"].items()
                    entity = field["Expression"]["SourceRef"]["Entity"]
                    definition = (model / f"{entity}.tmdl").read_text(encoding="utf-8")
                    name = re.escape(field["Property"])
                    assert re.search(rf"^\t+{kind.lower()} (?:'{name}'|{name})(?=\s|$)",
                                     definition, re.MULTILINE), file
        for first, second in combinations(positions, 2):
            assert (
                first["x"] + first["width"] <= second["x"]
                or second["x"] + second["width"] <= first["x"]
                or first["y"] + first["height"] <= second["y"]
                or second["y"] + second["height"] <= first["y"]
            ), page_id
