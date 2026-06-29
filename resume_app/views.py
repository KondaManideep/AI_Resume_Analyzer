from django.shortcuts import render
from resume_app.utils.pdf_reader import extract_text


def home(request):
    
    if request.method == 'POST':
        resume = request.FILES.get("resume")
        
        if resume:
            resume_text = extract_text(resume)
            
            print(resume_text)
            
            return render(
                request,
                "home.html", 
                {
                    "message": "Resume Uploaded Successfully!",
                    "resume_text": resume_text
                }
            )
    return render(request, "home.html")