from __future__ import unicode_literals, print_function

# from logging import debug
import uvicorn
from fastapi import File, UploadFile
from spacy.lang.en import English

# import PyPDF2


# from spacy import displacy
# from spacy.tokens import Doc


from config import HOST, PORT, app


@app.get("/")
async def main():
    return {"message": "Hello World"}


@app.post("/upload", tags=["Starting"])
async def file_upload(files: UploadFile = File(...)):
    nlp = English()
    # contents = files.file.read()
    contents = ["Hi there!", "...", "Myself Siva"]
    text = str(contents)
    doc = nlp(text)

    # all_page = []
    # with PyPDF2.open(files) as pdf:
    #     pdf_document = PyPDF2.PdfFileReader(pdf)
    #     pdf_document.getPage()
    #     for page in pdf_document.getPage:
    #         page = page.extract_text()
    #         all_page.append(page)
    # for sentences in all_page:
    # nlp.add_pipe(nlp.create_pipe('sentencizer'))
    # doc = nlp(se)
    # sentences = [sent.string.strip() for sent in doc.sents]

    # print(sentences)
    for token in doc:
        return (token, token.tag_, token.pos_, spacy.explain(token.tag_))


if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT)
