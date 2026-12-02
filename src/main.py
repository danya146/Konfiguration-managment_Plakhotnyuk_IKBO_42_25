import sys
from lark import Lark, Transformer, v_args
import xml.etree.ElementTree as ET

with open("src/grammar.lark", "r", encoding="utf-8") as f:
    grammar = f.read()

parser = Lark(grammar, parser="earley")

@v_args(inline=True)
class Transpiler(Transformer):
    def start(self, *items):
        root = ET.Element("program")
        for item in items:
            if isinstance(item, ET.Element):
                root.append(item)
        return root

    def constant_decl(self, name, value):
        elem = ET.Element("constant", name=str(name))
        if isinstance(value, ET.Element):
            elem.append(value)
        return elem

    def number(self, raw_val):
        raw_str = str(raw_val)
        if raw_str.lower().startswith("0x"):
            val = int(raw_str, 16)
        else:
            val = int(raw_str)
        elem = ET.Element("number")
        elem.text = str(val)
        return elem

    def string(self, text):
        elem = ET.Element("string")
        elem.text = str(text)
        return elem

    def array(self, *items):
        elem = ET.Element("array")
        for item in items:
            if isinstance(item, ET.Element):
                elem.append(item)
        return elem

    def operation(self, name, num):
        elem = ET.Element("operation", type="add")
        var_elem = ET.Element("var", name=str(name))
        elem.append(var_elem)
        if isinstance(num, ET.Element):
            elem.append(num)
        return elem

    def function_call(self, func, arg):
        elem = ET.Element("function", name=str(func))
        if isinstance(arg, ET.Element):
            elem.append(arg)
        return elem

def main():
    if len(sys.argv) != 3:
        print("Использование: python src/main.py <входной_файл> <выходной_файл>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    try:
        with open(input_file, "r", encoding="utf-8") as f:
            text = f.read()
        
        tree = parser.parse(text)
        xml_root = Transpiler().transform(tree)
        
        if isinstance(xml_root, ET.Element):
            ET.indent(xml_root, space="    ")
            xml_str = ET.tostring(xml_root, encoding="unicode")
            
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(xml_str)
                
            print(f"Успешно: {input_file} -> {output_file}")
        else:
            print("Ошибка: результат трансформации не является XML-элементом")
            
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()