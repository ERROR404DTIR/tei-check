import unittest
from main import NS,inspect_xml

class TEICheckTests(unittest.TestCase):
    def test_valid_minimal_tei(self):
        xml=f'<TEI xmlns="{NS}"><teiHeader><fileDesc><titleStmt><title>T</title></titleStmt><publicationStmt><p>P</p></publicationStmt><sourceDesc><p>S</p></sourceDesc></fileDesc></teiHeader><text><body><p>one two</p></body></text></TEI>'
        self.assertTrue(inspect_xml(xml)["valid"])
    def test_missing_header(self): self.assertFalse(inspect_xml("<TEI/>")["valid"])
    def test_bad_xml(self): self.assertFalse(inspect_xml("<TEI>")["valid"])
if __name__=="__main__": unittest.main()
