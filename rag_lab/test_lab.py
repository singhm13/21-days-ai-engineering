import unittest
from lab import bm25, rrf, rerank, deduplicate, load_chunks


class Tests(unittest.TestCase):
    def test_unique_ids(self):
        rows=load_chunks()
        self.assertEqual(len(rows),len({r["id"] for r in rows}))

    def test_exact_code(self):
        self.assertEqual(bm25("ERR-42",load_chunks())[0][0],"error42")

    def test_fusion(self):
        self.assertEqual(rrf([("a",2),("b",1)],[("b",10)])[0][0],"b")

    def test_rerank(self):
        by_id={r["id"]:r for r in load_chunks()}
        self.assertEqual(rerank("ERR-42",[("error24",.9),("error42",.5)],by_id)[0][0],"error42")

    def test_deduplication(self):
        self.assertEqual(deduplicate([[("a",1),("b",.5)],[("a",2),("c",1)]]),["a","b","c"])


if __name__=="__main__":
    unittest.main()
