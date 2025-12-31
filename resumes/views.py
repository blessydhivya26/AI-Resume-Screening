from django.shortcuts import render
from .models import Resume
import PyPDF2
import docx2txt
import re

def extract_text(file):
    text = ""
    if file.name.endswith('.pdf'):
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    elif file.name.endswith('.docx'):
        text = docx2txt.process(file)
    return text.lower()

def calculate_score(text):
    keywords = ['python', 'django', 'machine learning', 'ai', 'sql']
    score = 0
    for word in keywords:
        if re.search(word, text):
            score += 20
    return score

def home(request):
    result = None
    if request.method == 'POST':
        resume_file = request.FILES['resume']
        name = request.POST['name']
        email = request.POST['email']

        text = extract_text(resume_file)
        score = calculate_score(text)

        Resume.objects.create(
            name=name,
            email=email,
            resume=resume_file,
            score=score
        )

        result = score

    return render(request, 'resumes/index.html', {'result': result})
