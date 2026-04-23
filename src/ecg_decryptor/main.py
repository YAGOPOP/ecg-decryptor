from .functions import choose_mode, get_info
from os import makedirs
import os
from docxtpl import DocxTemplate
from importlib.resources import files


def main():
    template_path = files("ecg_decryptor").joinpath("assets/template.docx")
    save_dir = os.path.join(os.getcwd(), "output")
    makedirs(save_dir, exist_ok=True)

    while True:
        modef = choose_mode()
        if modef != 0:
            result = get_info(modef)
            docname = f"{save_dir}/ЭКГ {result["name"]}.docx"
            doc = DocxTemplate(template_path)
            doc.render(result)
            doc.save(docname)
            print(f"\n{"-" * 30}\nУспешно сохранено в {docname}\n{"-" * 30}\n")
        else:
            break

if __name__ == "__main__":
    main()