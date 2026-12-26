import tempfile
import unittest
from pathlib import Path
from pocketalert import load_model,predict
from vintage_benchmark import benchmark,sha256

ROOT=Path(__file__).resolve().parents[1]
class ModelTests(unittest.TestCase):
    def setUp(self):
        self.model=load_model(ROOT/"fixtures/toy-weights.json")
    def test_binary_presence(self):
        self.assertEqual(predict(self.model,"DEMAND"),predict(self.model,"demand demand"))
    def test_known_patterns(self):
        self.assertGreater(predict(self.model,"demand")["pattern_score"],.5)
        self.assertLess(predict(self.model,"calendar")["pattern_score"],.5)
    def test_abstention(self):
        self.assertTrue(predict(self.model,"unknown")["abstain"])
    def test_bounds(self):
        with self.assertRaises(ValueError): predict(self.model,"x"*4097)
    def test_invalid_model(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"bad.json";p.write_text('{"version":2}')
            with self.assertRaises(ValueError):load_model(p)
    def test_hash(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a";p.write_bytes(b"abc")
            self.assertEqual(sha256(p),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    def test_harness_not_real_inference(self):
        class Fake:
            def create_chat_completion(self,**kwargs):
                assert kwargs["max_tokens"]==64
                return {"choices":[{"message":{"content":"fixture only"}}],"usage":{"prompt_tokens":3,"completion_tokens":2}}
        times=iter([1.,3.])
        row=benchmark(Fake(),["synthetic"],clock=lambda:next(times))[0]
        self.assertEqual(row["end_to_end_tokens_per_second"],1.)
        self.assertEqual(row["output"],"fixture only")
if __name__=="__main__":
    unittest.main()
