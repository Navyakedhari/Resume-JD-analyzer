from fastapi import FastAPI, File, UploadFile, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import re
import shutil
from typing import List

app = FastAPI(title="Resume-JD Analysis API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://127.0.0.1:5000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Comprehensive skill definitions
SKILL_ALIASES = {
    # Programming Languages
    "python": ["python", "python3", "python 3", "py"],
    "java": ["java", "java 8", "java 11", "java 17", "jvm"],
    "javascript": ["javascript", "js", "nodejs", "node.js", "node", "ecmascript", "es6", "es2020"],
    "typescript": ["typescript", "ts"],
    "c++": ["c++", "cpp", "c/c++"],
    "c#": ["c#", "c sharp", ".net", "csharp"],
    "php": ["php", "php7", "php8"],
    "ruby": ["ruby", "ruby on rails", "rails"],
    "go": ["go", "golang"],
    "rust": ["rust", "rustlang"],
    "swift": ["swift", "swiftui"],
    "kotlin": ["kotlin", "kotlin/android"],
    "scala": ["scala", "scalalang"],
    
    # Web Technologies
    "html": ["html", "html5", "markup", "hypertext"],
    "css": ["css", "css3", "sass", "scss", "less", "stylus"],
    "react": ["react", "reactjs", "react.js", "react native", "jsx"],
    "angular": ["angular", "angularjs", "angular.js", "angular 2", "ng"],
    "vue": ["vue", "vuejs", "vue.js", "vuex"],
    "jquery": ["jquery", "jquery ui"],
    "bootstrap": ["bootstrap", "bootstrap 4", "bootstrap 5"],
    "tailwind": ["tailwind", "tailwindcss"],
    
    # Backend Frameworks
    "flask": ["flask", "flask-sqlalchemy", "flask-restful"],
    "django": ["django", "djangorestframework", "drf"],
    "fastapi": ["fastapi", "pydantic"],
    "spring": ["spring", "spring boot", "spring framework", "springmvc"],
    "express": ["express", "express.js", "expressjs"],
    "laravel": ["laravel", "eloquent"],
    "rails": ["ruby on rails", "rails", "activerecord"],
    "asp.net": ["asp.net", "asp.net core", "mvc"],
    
    # Databases
    "sql": ["sql", "mysql", "postgresql", "postgres", "sqlite", "database", "db"],
    "mongodb": ["mongodb", "mongo", "nosql", "document database"],
    "redis": ["redis", "cache", "caching"],
    "elasticsearch": ["elasticsearch", "elastic", "search engine"],
    "oracle": ["oracle", "oracle database", "pl/sql"],
    "sqlserver": ["sql server", "mssql", "t-sql"],
    "cassandra": ["cassandra", "nosql database"],
    "dynamodb": ["dynamodb", "aws dynamodb"],
    
    # Cloud & DevOps
    "aws": ["aws", "amazon web services", "ec2", "s3", "lambda", "rds", "cloud"],
    "azure": ["azure", "microsoft azure", "azure cloud"],
    "gcp": ["gcp", "google cloud", "google cloud platform", "gke"],
    "docker": ["docker", "containers", "containerization", "docker compose"],
    "kubernetes": ["kubernetes", "k8s", "kube", "orchestration"],
    "jenkins": ["jenkins", "ci/cd", "continuous integration"],
    "gitlab": ["gitlab", "gitlab ci"],
    "terraform": ["terraform", "infrastructure as code", "iac"],
    "ansible": ["ansible", "automation", "configuration management"],
    "nginx": ["nginx", "web server", "reverse proxy"],
    "apache": ["apache", "httpd", "web server"],
    
    # Tools & Technologies
    "git": ["git", "github", "gitlab", "bitbucket", "version control", "vcs"],
    "linux": ["linux", "ubuntu", "centos", "debian", "red hat", "rhel"],
    "windows": ["windows", "windows server", "microsoft windows"],
    "macos": ["macos", "mac os", "osx"],
    "bash": ["bash", "shell", "shell scripting", "command line"],
    "powershell": ["powershell", "windows scripting"],
    
    # Data & Analytics
    "excel": ["excel", "microsoft excel", "spreadsheet", "vba"],
    "tableau": ["tableau", "data visualization", "bi"],
    "powerbi": ["power bi", "powerbi", "microsoft bi"],
    "spark": ["spark", "apache spark", "big data"],
    "hadoop": ["hadoop", "big data", "hdfs"],
    "airflow": ["airflow", "data pipeline", "etl"],
    
    # Testing
    "junit": ["junit", "unit testing", "testing"],
    "pytest": ["pytest", "python testing"],
    "selenium": ["selenium", "automation testing", "ui testing"],
    "cypress": ["cypress", "e2e testing", "end to end testing"],
    "jest": ["jest", "javascript testing"],
    "mocha": ["mocha", "javascript testing"],
    
    # Mobile Development
    "android": ["android", "android studio", "kotlin/android", "java/android"],
    "ios": ["ios", "iphone", "ipad", "swift", "objective-c"],
    "reactnative": ["react native", "reactnative", "mobile development"],
    "flutter": ["flutter", "dart", "mobile development"],
    
    # AI/ML
    "tensorflow": ["tensorflow", "tf", "machine learning", "ml"],
    "pytorch": ["pytorch", "deep learning", "dl"],
    "scikit-learn": ["scikit-learn", "sklearn", "machine learning"],
    "keras": ["keras", "neural networks", "deep learning"],
    
    # Other Skills
    "rest": ["rest", "rest api", "restful", "web api"],
    "graphql": ["graphql", "gql", "api"],
    "microservices": ["microservices", "microservice architecture"],
    "agile": ["agile", "scrum", "kanban", "agile methodology"],
    "devops": ["devops", "site reliability", "sre"],
    "security": ["security", "cybersecurity", "information security"],
    "ui/ux": ["ui", "ux", "user interface", "user experience", "design"],
    "testing": ["testing", "qa", "quality assurance", "automation testing"],
    "monitoring": ["monitoring", "logging", "observability", "prometheus", "grafana"]
}

class JDRequest(BaseModel):
    jd: str

class RewriteRequest(BaseModel):
    resume_text: str
    jd: str

def extract_skills(text: str):
    """
    Enhanced skill extraction with better matching and validation
    """
    if not text:
        return []
    
    text = text.lower()
    found_skills = []
    
    # Extract skills with more sophisticated matching
    for skill, aliases in SKILL_ALIASES.items():
        skill_found = False
        
        for alias in aliases:
            # Look for whole word matches to avoid false positives
            pattern = r'\b' + re.escape(alias) + r'\b'
            if re.search(pattern, text):
                found_skills.append(skill)
                skill_found = True
                break
        
        # If skill is found, don't check other aliases for this skill
        if skill_found:
            continue
    
    # Remove duplicates while preserving order
    seen = set()
    unique_skills = []
    for skill in found_skills:
        if skill not in seen:
            seen.add(skill)
            unique_skills.append(skill)
    
    return unique_skills

def analyze_text_comprehensive(text: str, text_type: str = "resume"):
    """
    Comprehensive text analysis for both resume and job descriptions
    """
    if not text:
        return {
            "skills": [],
            "experience_level": None,
            "education_level": None,
            "years_experience": None,
            "action_verbs": [],
            "quantifiable_achievements": [],
            "keywords": []
        }
    
    text_lower = text.lower()
    
    # Extract skills
    skills = extract_skills(text)
    
    # Experience level detection
    exp_patterns = {
        'entry': ['entry level', 'junior', '0-1', '0 to 1', 'fresher', 'recent graduate', 'intern', 'trainee'],
        'mid': ['mid level', '2-5', '2 to 5', 'intermediate', 'experienced', '3-5', '3 to 5'],
        'senior': ['senior', '5-10', '5 to 10', 'lead', 'principal', '6-10', '6 to 10'],
        'expert': ['expert', '10+', '10 plus', 'architect', 'staff', 'principal architect', '15+']
    }
    
    experience_level = None
    for level, patterns in exp_patterns.items():
        if any(pattern in text_lower for pattern in patterns):
            experience_level = level
            break
    
    # Extract years of experience
    years_patterns = [
        r'(\d+)\+?\s*years?\s*(?:of\s*)?(?:experience|exp)?',
        r'(\d+)\s*-\s*(\d+)\s*years?',
        r'experience\s*:\s*(\d+)',
        r'exp\s*:\s*(\d+)'
    ]
    
    years_experience = None
    for pattern in years_patterns:
        match = re.search(pattern, text_lower)
        if match:
            years_experience = match.group(1)
            break
    
    # Education level detection
    edu_patterns = {
        'high_school': ['high school', 'diploma', 'ged', 'sslc', 'hsc'],
        'bachelor': ['bachelor', 'b.s.', 'b.a.', 'b.tech', 'b.e.', 'undergraduate', 'degree', 'graduation'],
        'master': ['master', 'm.s.', 'm.a.', 'm.tech', 'm.e.', 'graduate', 'mba', 'postgraduate'],
        'phd': ['phd', 'doctorate', 'doctoral', 'ph.d.', 'doctor']
    }
    
    education_level = None
    for level, patterns in edu_patterns.items():
        if any(pattern in text_lower for pattern in patterns):
            education_level = level
            break
    
    # Action verbs detection
    action_verbs = [
        'developed', 'implemented', 'created', 'managed', 'led', 'designed', 'built',
        'optimized', 'improved', 'increased', 'decreased', 'reduced', 'achieved',
        'launched', 'deployed', 'maintained', 'coordinated', 'supervised', 'trained',
        'mentored', 'solved', 'analyzed', 'engineered', 'architected', 'delivered',
        'automated', 'streamlined', 'enhanced', 'integrated', 'migrated', 'refactored'
    ]
    
    found_action_verbs = []
    for verb in action_verbs:
        if verb in text_lower:
            found_action_verbs.append(verb)
    
    # Quantifiable achievements detection
    quant_patterns = [
        r'\d+%',
        r'\$\d+(?:k|m|b)?',
        r'\d+\s*(?:million|billion|thousand)',
        r'\d+\s*(?:users|customers|clients)',
        r'\d+\s*(?:projects|products|features)',
        r'\d+x\s*(?:improvement|increase|speedup)',
        r'reduced\s+by\s+\d+%',
        r'improved\s+by\s+\d+%'
    ]
    
    quantifiable_achievements = []
    for pattern in quant_patterns:
        matches = re.findall(pattern, text_lower)
        quantifiable_achievements.extend(matches)
    
    # Extract important keywords (excluding common words)
    common_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 
        'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 
        'did', 'will', 'would', 'could', 'should', 'may', 'might', 'can', 'must', 'i', 'we',
        'our', 'my', 'me', 'you', 'your', 'they', 'them', 'their', 'he', 'she', 'him', 'her'
    }
    
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text_lower)
    keywords = [word for word in words if word not in common_words and len(word) > 3]
    
    # Get most frequent keywords
    from collections import Counter
    keyword_counts = Counter(keywords)
    top_keywords = [word for word, count in keyword_counts.most_common(20)]
    
    return {
        "skills": skills,
        "experience_level": experience_level,
        "education_level": education_level,
        "years_experience": years_experience,
        "action_verbs": found_action_verbs,
        "quantifiable_achievements": quantifiable_achievements,
        "keywords": top_keywords
    }

def analyze_job_description_simple(jd_text: str):
    """Enhanced job description analysis using comprehensive analysis"""
    return analyze_text_comprehensive(jd_text, "job_description")

def generate_fallback_tips(missing_skills, all_skills):
    """Generate improvement tips based on missing skills"""
    tips = []
    
    if missing_skills:
        tips.append(f"• Add these key skills: {', '.join(missing_skills[:5])}")
    
    if len(missing_skills) > 5:
        tips.append(f"• Consider developing {len(missing_skills) - 5} additional skills")
    
    if len(all_skills) > 0:
        match_rate = ((len(all_skills) - len(missing_skills)) / len(all_skills)) * 100
        if match_rate < 50:
            tips.append("• Focus on core skills that match the job requirements")
    
    tips.extend([
        "• Quantify achievements with specific metrics and results",
        "• Use action verbs that align with the job description",
        "• Tailor your resume to highlight relevant experience for this role"
    ])
    
    return "\n".join(tips[:5])  # Return top 5 tips

def calculate_comprehensive_score(resume_text, jd_text, resume_skills, jd_skills):
    """
    Calculate a comprehensive score based on multiple factors:
    1. Skill matching (40% weight)
    2. Experience level matching (25% weight)
    3. Education requirements (15% weight)
    4. Keyword density (10% weight)
    5. Action verbs and achievements (10% weight)
    """
    total_score = 0.0
    score_breakdown = {}
    
    # 1. Skill Matching (40% weight)
    if jd_skills:
        matched_skills = [skill for skill in jd_skills if skill in resume_skills]
        skill_score = (len(matched_skills) / len(jd_skills)) * 100
        total_score += skill_score * 0.4
        score_breakdown['skill_matching'] = {
            'score': round(skill_score, 2),
            'weight': 40,
            'matched': len(matched_skills),
            'total': len(jd_skills),
            'matched_skills': matched_skills,
            'missing_skills': [skill for skill in jd_skills if skill not in resume_skills]
        }
    else:
        score_breakdown['skill_matching'] = {'score': 0, 'weight': 40, 'matched': 0, 'total': 0}
    
    # 2. Experience Level Matching (25% weight)
    experience_score = calculate_experience_score(resume_text, jd_text)
    total_score += experience_score * 0.25
    score_breakdown['experience_matching'] = {
        'score': round(experience_score, 2),
        'weight': 25
    }
    
    # 3. Education Requirements (15% weight)
    education_score = calculate_education_score(resume_text, jd_text)
    total_score += education_score * 0.15
    score_breakdown['education_matching'] = {
        'score': round(education_score, 2),
        'weight': 15
    }
    
    # 4. Keyword Density (10% weight)
    keyword_score = calculate_keyword_score(resume_text, jd_text)
    total_score += keyword_score * 0.1
    score_breakdown['keyword_density'] = {
        'score': round(keyword_score, 2),
        'weight': 10
    }
    
    # 5. Action Verbs and Achievements (10% weight)
    achievement_score = calculate_achievement_score(resume_text)
    total_score += achievement_score * 0.1
    score_breakdown['achievements'] = {
        'score': round(achievement_score, 2),
        'weight': 10
    }
    
    return {
        'total_score': round(total_score, 2),
        'breakdown': score_breakdown,
        'grade': get_score_grade(total_score),
        'recommendations': generate_recommendations(score_breakdown, resume_skills, jd_skills)
    }

def calculate_experience_score(resume_text, jd_text):
    """Calculate experience matching score"""
    resume_text_lower = resume_text.lower()
    jd_text_lower = jd_text.lower()
    
    # Experience level indicators
    exp_patterns = {
        'entry': ['entry level', 'junior', '0-1', '0 to 1', 'fresher', 'recent graduate'],
        'mid': ['mid level', '2-5', '2 to 5', 'intermediate', 'experienced'],
        'senior': ['senior', '5-10', '5 to 10', 'lead', 'principal'],
        'expert': ['expert', '10+', '10 plus', 'architect', 'staff']
    }
    
    resume_exp_level = None
    jd_exp_level = None
    
    for level, patterns in exp_patterns.items():
        if any(pattern in resume_text_lower for pattern in patterns):
            resume_exp_level = level
        if any(pattern in jd_text_lower for pattern in patterns):
            jd_exp_level = level
    
    if not jd_exp_level:
        return 75  # Default score if no experience requirement found
    
    exp_hierarchy = {'entry': 0, 'mid': 1, 'senior': 2, 'expert': 3}
    
    if resume_exp_level is None:
        resume_level_num = 1  # Assume mid-level if not specified
    else:
        resume_level_num = exp_hierarchy[resume_exp_level]
    
    jd_level_num = exp_hierarchy[jd_exp_level]
    
    if resume_level_num >= jd_level_num:
        return 100
    elif resume_level_num == jd_level_num - 1:
        return 70
    else:
        return 40

def calculate_education_score(resume_text, jd_text):
    """Calculate education matching score"""
    resume_text_lower = resume_text.lower()
    jd_text_lower = jd_text.lower()
    
    education_keywords = {
        'high_school': ['high school', 'diploma', 'ged'],
        'bachelor': ['bachelor', 'b.s.', 'b.a.', 'undergraduate', 'degree'],
        'master': ['master', 'm.s.', 'm.a.', 'graduate', 'mba'],
        'phd': ['phd', 'doctorate', 'doctoral', 'ph.d.']
    }
    
    resume_education = set()
    jd_education = set()
    
    for level, keywords in education_keywords.items():
        if any(keyword in resume_text_lower for keyword in keywords):
            resume_education.add(level)
        if any(keyword in jd_text_lower for keyword in keywords):
            jd_education.add(level)
    
    if not jd_education:
        return 85  # Default score if no education requirement
    
    education_hierarchy = {'high_school': 0, 'bachelor': 1, 'master': 2, 'phd': 3}
    
    resume_level = max([education_hierarchy.get(edu, 0) for edu in resume_education]) if resume_education else 1
    jd_level = max([education_hierarchy.get(edu, 0) for edu in jd_education]) if jd_education else 1
    
    if resume_level >= jd_level:
        return 100
    elif resume_level == jd_level - 1:
        return 75
    else:
        return 50

def calculate_keyword_score(resume_text, jd_text):
    """Calculate keyword density score"""
    resume_words = set(resume_text.lower().split())
    jd_words = set(jd_text.lower().split())
    
    # Filter out common words
    common_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'can', 'must'}
    
    resume_keywords = resume_words - common_words
    jd_keywords = jd_words - common_words
    
    if not jd_keywords:
        return 70
    
    common_keywords = resume_keywords & jd_keywords
    return (len(common_keywords) / len(jd_keywords)) * 100

def calculate_achievement_score(resume_text):
    """Calculate achievement and action verb score"""
    action_verbs = [
        'developed', 'implemented', 'created', 'managed', 'led', 'designed', 'built',
        'optimized', 'improved', 'increased', 'decreased', 'reduced', 'achieved',
        'launched', 'deployed', 'maintained', 'coordinated', 'supervised', 'trained',
        'mentored', 'solved', 'analyzed', 'engineered', 'architected', 'delivered'
    ]
    
    # Look for action verbs and quantifiable achievements
    resume_text_lower = resume_text.lower()
    action_verb_count = sum(1 for verb in action_verbs if verb in resume_text_lower)
    
    # Look for numbers/percentages (indicators of quantifiable achievements)
    number_matches = re.findall(r'\d+(?:%|\+|million|billion|thousand)?', resume_text_lower)
    
    # Score based on action verbs and quantifiable results
    action_score = min(action_verb_count * 10, 50)  # Max 50 points from action verbs
    quantifiable_score = min(len(number_matches) * 10, 50)  # Max 50 points from numbers
    
    return action_score + quantifiable_score

def get_score_grade(score):
    """Get letter grade and interpretation for score"""
    if score >= 90:
        return {'grade': 'A+', 'interpretation': 'Excellent Match', 'color': '#10b981'}
    elif score >= 80:
        return {'grade': 'A', 'interpretation': 'Strong Match', 'color': '#22c55e'}
    elif score >= 70:
        return {'grade': 'B', 'interpretation': 'Good Match', 'color': '#84cc16'}
    elif score >= 60:
        return {'grade': 'C', 'interpretation': 'Moderate Match', 'color': '#eab308'}
    elif score >= 50:
        return {'grade': 'D', 'interpretation': 'Weak Match', 'color': '#f97316'}
    else:
        return {'grade': 'F', 'interpretation': 'Poor Match', 'color': '#ef4444'}

def generate_recommendations(score_breakdown, resume_skills, jd_skills):
    """Generate specific recommendations based on score breakdown"""
    recommendations = []
    
    # Skill recommendations
    skill_data = score_breakdown.get('skill_matching', {})
    if skill_data.get('score', 0) < 70:
        missing_skills = skill_data.get('missing_skills', [])
        if missing_skills:
            recommendations.append({
                'priority': 'high',
                'category': 'Skills',
                'message': f'Add these key skills: {", ".join(missing_skills[:5])}',
                'action': 'Highlight relevant experience and consider certifications'
            })
    
    # Experience recommendations
    exp_data = score_breakdown.get('experience_matching', {})
    if exp_data.get('score', 0) < 70:
        recommendations.append({
            'priority': 'high',
            'category': 'Experience',
            'message': 'Experience level may not meet requirements',
            'action': 'Emphasize relevant projects and transferable skills'
        })
    
    # Achievement recommendations
    achievement_data = score_breakdown.get('achievements', {})
    if achievement_data.get('score', 0) < 60:
        recommendations.append({
            'priority': 'medium',
            'category': 'Achievements',
            'message': 'Add more quantifiable achievements',
            'action': 'Include specific metrics, percentages, and results'
        })
    
    # Keyword recommendations
    keyword_data = score_breakdown.get('keyword_density', {})
    if keyword_data.get('score', 0) < 60:
        recommendations.append({
            'priority': 'medium',
            'category': 'Keywords',
            'message': 'Increase keyword alignment with job description',
            'action': 'Use terminology from the job description naturally'
        })
    
    return recommendations

@app.get("/")
def read_root():
    return {"message": "Resume-JD Analysis API is running"}

@app.post("/analyze-jd")
def analyze_jd(request: JDRequest):
    analysis = analyze_job_description_simple(request.jd)
    return {
        "analysis": analysis
    }

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    try:
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Extract text from resume
        resume_text = ""
        try:
            if file.filename.endswith('.txt'):
                with open(file_path, 'r', encoding='utf-8') as f:
                    resume_text = f.read()
            elif file.filename.endswith('.pdf'):
                import pdfplumber
                with pdfplumber.open(file_path) as pdf:
                    for page in pdf.pages:
                        resume_text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error extracting text: {e}")
            resume_text = "Resume text extraction failed"
        
        # Use comprehensive analysis
        resume_analysis = analyze_text_comprehensive(resume_text, "resume")
        
        return {
            "filename": file.filename,
            "text": resume_text,
            "skills": resume_analysis["skills"],
            "analysis": resume_analysis
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@app.post("/compare")
def compare(jd_skills: str = Query(...), file: UploadFile = File(...)):
    try:
        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract text from resume
        resume_text = ""
        try:
            if file.filename.endswith('.txt'):
                with open(file_path, 'r', encoding='utf-8') as f:
                    resume_text = f.read()
            elif file.filename.endswith('.pdf'):
                import pdfplumber
                with pdfplumber.open(file_path) as pdf:
                    for page in pdf.pages:
                        resume_text += page.extract_text() + "\n"
        except:
            resume_text = ""
        
        # Comprehensive analysis of resume
        resume_analysis = analyze_text_comprehensive(resume_text, "resume")
        resume_skills = resume_analysis["skills"]
        
        # Parse JD skills from query parameter
        skills_list = [s.strip() for s in jd_skills.split(",") if s.strip()]
        
        # Create JD text for comprehensive scoring
        jd_text = " ".join(skills_list)
        
        # Calculate comprehensive score
        score_analysis = calculate_comprehensive_score(resume_text, jd_text, resume_skills, skills_list)
        
        # Generate improvement tips
        improvement_tips = generate_fallback_tips(score_analysis['breakdown']['skill_matching'].get('missing_skills', []), skills_list)
        
        return {
            "match_score": score_analysis['total_score'],
            "matched_skills": score_analysis['breakdown']['skill_matching'].get('matched_skills', []),
            "missing_skills": score_analysis['breakdown']['skill_matching'].get('missing_skills', []),
            "improvement_tips": improvement_tips,
            "score_breakdown": score_analysis['breakdown'],
            "grade": score_analysis['grade'],
            "recommendations": score_analysis['recommendations'],
            "resume_analysis": resume_analysis,
            "resume_skills": resume_skills,
            "jd_skills": skills_list
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Comparison failed: {str(e)}")

@app.post("/rewrite-resume")
async def rewrite_resume(request: RewriteRequest):
    try:
        # Extract skills from both resume and JD
        resume_skills = extract_skills(request.resume_text)
        jd_skills = extract_skills(request.jd)
        
        # Find missing skills
        missing_skills = [skill for skill in jd_skills if skill not in resume_skills]
        
        # Generate improvement suggestions using AI
        improvement_tips = generate_fallback_tips(missing_skills, jd_skills)
        
        # Create rewrite prompt
        rewrite_prompt = f"""
        Rewrite the following resume section to better match the job description requirements.

        RESUME SECTION TO IMPROVE:
        {request.resume_text}

        JOB DESCRIPTION REQUIREMENTS:
        {request.jd}

        MISSING SKILLS TO INCORPORATE:
        {', '.join(missing_skills)}

        Rewrite the resume section following these guidelines:
        1. Start with strong action verbs (Developed, Implemented, Led, Managed, etc.)
        2. Incorporate missing skills naturally into the content
        3. Add quantifiable metrics and achievements where possible
        4. Use terminology from the job description
        5. Keep it concise and professional
        6. Format as bullet points starting with •
        7. Focus on results and impact

        Return ONLY the improved resume content, no explanations or introductions.
        """
        
        # Use AI to rewrite (or fallback)
        try:
            import google.generativeai as genai
            genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(rewrite_prompt)
            rewritten_text = response.text
        except Exception as e:
            # Fallback: basic improvement suggestions with better formatting
            improvement_points = []
            
            # Add missing skills - ensure they are strings
            if missing_skills:
                missing_skills_str = [str(skill) for skill in missing_skills]
                improvement_points.append(f"• Highlight experience with {', '.join(missing_skills_str)}")
            
            # Add general improvements
            improvement_points.extend([
                "• Use stronger action verbs (Developed, Implemented, Led, Managed)",
                "• Add quantifiable achievements with specific metrics",
                "• Align terminology with job description keywords",
                "• Focus on results and business impact"
            ])
            
            rewritten_text = '\n'.join(improvement_points)
        
        return {
            "original_text": request.resume_text,
            "rewritten_text": rewritten_text,
            "missing_skills": missing_skills,
            "improvement_tips": improvement_tips,
            "match_analysis": {
                "resume_skills": resume_skills,
                "jd_skills": jd_skills,
                "missing_count": len(missing_skills)
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Rewrite failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8003)
