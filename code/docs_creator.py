from docxtpl import DocxTemplate


def creator(collector_dict, template_path):
    docs = DocxTemplate(template_path)
    docs.render(collector_dict)
    address = collector_dict['address']
    docs.save(f'Results/{address}.docx')