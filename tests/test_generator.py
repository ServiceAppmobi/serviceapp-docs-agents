import importlib.util, tempfile, unittest
from pathlib import Path
SCRIPT=Path(__file__).parents[1]/"scripts"/"generate_api_docs.py"
spec=importlib.util.spec_from_file_location("generator",SCRIPT); generator=importlib.util.module_from_spec(spec); spec.loader.exec_module(generator)
class GeneratorTests(unittest.TestCase):
    def test_extracts_http_method_route_summary_and_parameter(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"SampleController.cs"
            f.write_text('''/// <summary>Returns a sample result.</summary>\n/// <param name="id">Sample identifier.</param>\n[HttpGet("sample/{id}")]\npublic Task<string> GetSample(int id) { return null; }\n''',encoding="utf-8")
            got=generator.parse_file(f)
            self.assertEqual(len(got),1); self.assertEqual(got[0]["http_method"],"GET")
            self.assertIn("sample/{id}",got[0]["route"]); self.assertEqual(got[0]["action"],"GetSample")
            self.assertEqual(got[0]["parameters"][0]["name"],"id")
if __name__=="__main__": unittest.main()
