import pytest
from lark import Lark
from src.main import Transpiler
import xml.etree.ElementTree as etree

ARRAY_SIZE = 2

with open("src/grammar.lark", "r", encoding="utf-8") as f:
    parser = Lark(f.read(), parser="earley")

def parse_and_transpile(code):
    tree = parser.parse(code)
    return Transpiler().transform(tree)

def print_xml(name, xml):
    etree.indent(xml, space="    ")
    print(f"\n--- Результат теста {name} ---")
    print(etree.tostring(xml, encoding="unicode"))
    print("-" * 30)

def test_constant_decl():
    xml = parse_and_transpile("let x = 0x1A;")
    print_xml("constant_decl", xml)
    assert xml.tag == "program"
    assert xml[0][0].text == "26"

def test_array():
    xml = parse_and_transpile("let arr = [0x1; 0x2];")
    print_xml("array", xml)
    assert xml[0][0].tag == "array"
    assert len(xml[0][0]) == ARRAY_SIZE

def test_string():
    xml = parse_and_transpile("let s = q(test);")
    print_xml("string", xml)
    assert xml[0][0].tag == "string"

def test_operation():
    xml = parse_and_transpile("let res = ^{ + a 1 };")
    print_xml("operation", xml)
    assert xml[0][0].tag == "operation"

def test_sort_function():
    xml = parse_and_transpile("let arr = [0x3; 0x1]; let s = sort(arr);")
    print_xml("sort_function", xml)
    assert xml[1][0].tag == "function"
    assert xml[1][0].get("name") == "sort"

def test_min_function():
    xml = parse_and_transpile("let arr = [0x5; 0x2]; let m = min(arr);")
    print_xml("min_function", xml)
    assert xml[1][0].tag == "function"
    assert xml[1][0].get("name") == "min"

def test_nested_array():
    xml = parse_and_transpile("let nested = [0x1; [0x2; 0x3]];")
    print_xml("nested_array", xml)
    assert xml[0][0].tag == "array"
    assert xml[0][0][1].tag == "array"
