import pytest
from lark import Lark
from src.main import Transpiler
import xml.etree.ElementTree as ET

with open("src/grammar.lark", "r", encoding="utf-8") as f:
    parser = Lark(f.read(), parser="earley")

def parse_and_transpile(code):
    tree = parser.parse(code)
    return Transpiler().transform(tree)

def print_xml(name, xml):
    ET.indent(xml, space="    ")
    print(f"\n--- Результат теста {name} ---")
    print(ET.tostring(xml, encoding="unicode"))
    print("-" * 30)

def test_constant_decl():
    xml = parse_and_transpile("let x = 0x1A;")
    print_xml("constant_decl", xml)
    assert xml.tag == "program"
    assert xml[0].tag == "constant"
    assert xml[0].get("name") == "x"
    assert xml[0][0].text == "26"

def test_array():
    xml = parse_and_transpile("let arr = [0x1; 0x2];")
    print_xml("array", xml)
    assert xml[0][0].tag == "array"
    assert len(xml[0][0]) == 2
    assert xml[0][0][0].text == "1"
    assert xml[0][0][1].text == "2"

def test_string():
    xml = parse_and_transpile("let s = q(test);")
    print_xml("string", xml)
    assert xml[0][0].tag == "string"
    assert xml[0][0].text == "test"

def test_operation():
    xml = parse_and_transpile("let res = ^{ + a 1 };")
    print_xml("operation", xml)
    assert xml[0][0].tag == "operation"
    assert xml[0][0].get("type") == "add"
    assert xml[0][0][0].tag == "var"
    assert xml[0][0][0].get("name") == "a"
    assert xml[0][0][1].text == "1"