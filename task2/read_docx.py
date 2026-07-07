import zipfile
import xml.etree.ElementTree as ET
import os

def read_docx(file_path):
    if not os.path.exists(file_path):
        return f"File not found: {file_path}"
    
    try:
        with zipfile.ZipFile(file_path) as z:
            xml_content = z.read('word/document.xml')
            root = ET.fromstring(xml_content)
            namespaces = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            
            paragraphs = []
            for para in root.findall('.//w:p', namespaces):
                text_elems = para.findall('.//w:t', namespaces)
                text = "".join([t.text for t in text_elems if t.text])
                if text:
                    paragraphs.append(text)
            return "\n".join(paragraphs)
    except Exception as e:
        return f"Error reading {file_path}: {e}"

if __name__ == "__main__":
    for doc in ["FastAPI_CRUD_Intern_Task.docx", "FastAPI_Auth_Relationships_Intern_Task.docx"]:
        path = os.path.join("..", doc)
        out_name = doc.replace(".docx", ".txt")
        content = read_docx(path)
        with open(out_name, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Written {out_name}")
