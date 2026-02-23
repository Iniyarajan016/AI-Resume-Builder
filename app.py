from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/resume', methods=['POST'])
def resume():
    name = request.form.get('name', '')
    title = request.form.get('title', '')
    email = request.form.get('email', '')
    phone = request.form.get('phone', '')
    about = request.form.get('about', '')
    skills = request.form.get('skills', '')
    education = request.form.get('education', '')
    experience = request.form.get('experience', '')
    project = request.form.get('project', '')
    certifications = request.form.get('certifications', '')
    
    # Process textareas to handle newlines and skills list
    skills_list = [s.strip() for s in skills.split(',')] if skills else []
    
    return render_template('resume.html', 
                           name=name, 
                           title=title, 
                           email=email,
                           phone=phone,
                           about=about,
                           skills=skills_list, 
                           education=education, 
                           experience=experience,
                           project=project,
                           certifications=certifications)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
