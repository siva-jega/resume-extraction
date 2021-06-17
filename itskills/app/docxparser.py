from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from pathlib import Path
import docx
import pdfplumber.pdf, pdfplumber.page
import mysql.connector


# from ODTReader.odtreader import odtToText #ERROR FILEc
import re

app = Flask(__name__)
try:
    connection = mysql.connector.connect(
        host="localhost", port=3306, user="root", passwd="password", db="skills"
    )
except Exception as e:
    print("Error connecting to MySQL", e)
    exit(1)


def get_skills_from_db():
    skills = []
    try:
        sql_select_Query = "select skill_name from parser_reference_assoc"
        cursor = connection.cursor()
        cursor.execute(sql_select_Query)
        records = cursor.fetchall()
        for row in records:
            skills.append(row[0])
    except Exception as err:
        print("Error Connecting MySQL table", err)

    return skills


app.config["UPLOAD_FOLDER"] = Path.joinpath(Path(__file__).parent.parent, "resumes")


def save_file(filename, fileobj):
    fileobj.save(Path.joinpath(app.config["UPLOAD_FOLDER"], filename))


def process_docx(filename):
    full_path = Path.joinpath(app.config["UPLOAD_FOLDER"], filename)
    doc = docx.Document(full_path)
    textarr = []
    for p in doc.paragraphs:
        if p.text:
            textarr.append(p.text)
    for t in doc.tables:
        for r in t.rows:
            for c in r.cells:
                if c.text:
                    textarr.append(c.text)
    mail_id = None
    for elm in textarr:
        regex = re.search("([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)", elm)
        if regex:
            mail_id = regex.group(1)
            break
    return mail_id


def process_pdf(filename):
    full_path = Path.joinpath(app.config["UPLOAD_FOLDER"], filename)
    all_page = []
    with pdfplumber.open(full_path) as pdf:
        for page in pdf.pages:
            page = page.extract_text()
            all_page.append(page)
        # emails = re.findall("([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)", page)
        # print(emails)

    all_lines = []
    for i in all_page:
        all_lines.extend(i.split("\n"))

    skills = set()
    skill_set = get_skills_from_db()
    for t in all_lines:
        for ss in skill_set:
            if ss in t:
                skills.add(ss)
                break
    return "<br />".join(skills)


def process_txt(filename):
    full_path = Path.joinpath(app.config["UPLOAD_FOLDER"], filename)
    file = open(full_path, "r")
    mail_id = None
    for elm in file:
        regex = re.search("([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)", elm)
        if regex:
            mail_id = regex.group(1)
            break
    return mail_id


def process_odt(filename):
    # full_path = Path.joinpath(app.config["UPLOAD_FOLDER"], filename)
    # text = odtToText(full_path)
    # mail_id = None
    # for elm in text:
    #     regex = re.search("([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)", elm)
    #     if regex:
    #         mail_id = regex.group(1)
    #         break
    # return mail_id
    return f"odt {filename}processed successfully"


def process_docm(filename):
    return f"docm {filename}processed successfully"


def process_ott(filename):
    return f"ott {filename}processed successfully"


def process_file(filename, fileobj):
    ext = filename.split(".")[-1]
    if ext == "pdf":
        save_file(filename, fileobj)
        return process_pdf(filename)
    elif ext == "docx":
        save_file(filename, fileobj)
        return process_docx(filename)
    elif ext == "txt":
        save_file(filename, fileobj)
        return process_txt(filename)
    elif ext == "odt":
        save_file(filename, fileobj)
        return process_odt(filename)
    elif ext == "docm":
        save_file(filename, fileobj)
        return process_docm(filename)
    elif ext == "ott":
        save_file(filename, fileobj)
        return process_ott(filename)
    else:
        return "Unknown extension found"


@app.route("/")
def hello():
    return "hello"


@app.route("/upload", methods=["GET"])
def renderform():
    return render_template("upload.html")


@app.route("/upload", methods=["POST"])
def upload_file():
    f = request.files["file"]
    filename = secure_filename(f.filename)
    return process_file(filename, f)


if __name__ == "__main__":
    app.debug = True
    app.run(host="0.0.0.0", debug=True)