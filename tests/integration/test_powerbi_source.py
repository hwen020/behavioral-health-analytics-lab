import csv
import re

from src.paths import CURATED, ROOT


def test_powerbi_partitions_bind_to_curated_csv_headers():
    model = ROOT / "powerbi/project/BehavioralHealth.SemanticModel/definition"
    expressions = (model / "expressions.tmdl").read_text(encoding="utf-8")
    assert "expression LoadCuratedCsv =" in expressions
    assert "Table.PromoteHeaders(" in expressions
    tables = sorted((model / "tables").glob("*.tmdl"))
    assert len(tables) == 6
    for table in tables:
        definition = table.read_text(encoding="utf-8")
        binding = re.search(r'source = LoadCuratedCsv\("([^"]+\.csv)"\)', definition)
        assert binding, table.name
        columns = set(re.findall(r"sourceColumn: (\w+)", definition))
        with (CURATED / binding.group(1)).open(encoding="utf-8", newline="") as stream:
            headers = set(next(csv.reader(stream)))
        assert columns and columns <= headers, (table.name, columns - headers)
