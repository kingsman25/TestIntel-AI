from engine import analyze,parse,redact
import pytest
@pytest.mark.parametrize('text,category',[('NullPointerException','application_defect'),('NoSuchElementException','automation_issue'),('missing test data','test_data_problem'),('Connection refused','environment_failure'),('Connection refused NullPointerException','inconclusive'),('timeout','inconclusive')])
def test_classify(text,category): assert analyze('test',text)['category']==category
def test_xml(): assert len(parse('x.xml',b'<testsuite><testcase name="ok"/><testcase name="bad"><failure>oops</failure></testcase></testsuite>'))==1
def test_redact(): assert 'abc123' not in redact('password=abc123')
