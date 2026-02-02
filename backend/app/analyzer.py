import google.generativeai as genai
from app.config import MODEL_NAME
from app.prompts import JD_SUMMARY_PROMPT, RESUME_IMPROVEMENT_PROMPT

# Try to initialize AI model, but don't crash if it fails
model = None
AI_AVAILABLE = False

CORE_SKILLS = ["python", "sql", "flask"]
SECONDARY_SKILLS = ["django", "git"]
OPTIONAL_SKILLS = ["docker", "aws"]

SKILL_ALIASES = {
    "python": ["python", "python3"],
    "sql": ["sql", "mysql", "postgresql", "database"],
    "git": ["git", "github", "version control"],
    "aws": ["aws", "ec2", "s3", "cloud"],
    "docker": ["docker", "container"],
    "flask": ["flask"],
    "django": ["django"],
}

try:
    model = genai.GenerativeModel(MODEL_NAME)
    # Test with a very simple request
    test_response = model.generate_content("Hi", generation_config=genai.types.GenerationConfig(
        candidate_count=1,
        max_output_tokens=10,
    ))
    if test_response and test_response.text:
        AI_AVAILABLE = True
        print(f"AI Model {MODEL_NAME} is working")
    else:
        print("AI Model test failed - using fallback mode")
except Exception as e:
    print(f"AI Model not available: {e}")
    print("Application will work in fallback mode without AI")
    model = None
    AI_AVAILABLE = False

def extract_skills(text: str):
    text = text.lower()
    found = []

    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            if alias in text:
                found.append(skill)
                break

    return list(set(found))


def compare_skills(jd_skills, resume_skills):
    matched = []
    missing = []

    score = 0
    max_score = 0

    for skill in jd_skills:
        if skill in CORE_SKILLS:
            weight = 4
        elif skill in SECONDARY_SKILLS:
            weight = 2
        else:
            weight = 1

        max_score += weight

        if skill in resume_skills:
            matched.append(skill)
            score += weight
        else:
            missing.append(skill)

    match_percentage = round((score / max_score) * 100) if max_score else 0

    return match_percentage, matched, missing


def analyze_job_description(jd_text):
    try:
        if not jd_text or jd_text.strip() == "":
            return "No job description provided"
        
        if not AI_AVAILABLE:
            # Fallback analysis without AI
            lines = jd_text.strip().split('\n')
            skills = []
            tools = []
            keywords = []
            
            for line in lines:
                line_lower = line.lower()
                # Common tech skills
                common_skills = ['python', 'java', 'javascript', 'sql', 'aws', 'docker', 'git', 'react', 'node.js', 'html', 'css']
                for skill in common_skills:
                    if skill in line_lower and skill not in skills:
                        skills.append(skill)
                
                # Common tools
                common_tools = ['github', 'jira', 'slack', 'vscode', 'docker', 'kubernetes']
                for tool in common_tools:
                    if tool in line_lower and tool not in tools:
                        tools.append(tool)
            
            return f"""Role Summary: {lines[0] if lines else "No summary available"}

Required Skills: {', '.join(skills[:10]) if skills else 'Not specified'}

Tools / Technologies: {', '.join(tools[:5]) if tools else 'Not specified'}

ATS Keywords: {', '.join(skills[:8] + tools[:3]) if skills or tools else 'Not specified'}
"""
        
        response = model.generate_content(
            JD_SUMMARY_PROMPT.format(jd=jd_text)
        )
        return response.text
    except Exception as e:
        print(f"Error analyzing JD: {e}")
        return f"Error analyzing job description: {str(e)}"


def compare_resume_with_jd(jd_skills, resume_skills):
    try:
        if not jd_skills:
            return {
                "match_percentage": 0,
                "matched_skills": [],
                "missing_skills": [],
                "improvement_tips": "No job skills provided for comparison"
            }
        
        jd_set = set(jd_skills)
        resume_set = set(resume_skills)

        matched = list(jd_set & resume_set)
        missing = list(jd_set - resume_set)

        match_percentage = round((len(matched) / len(jd_set)) * 100, 2) if jd_set else 0

        if not AI_AVAILABLE:
            # Fallback improvement tips without AI
            tips = []
            if missing:
                tips.append(f"Add these missing skills to your resume: {', '.join(missing[:3])}")
            if match_percentage < 50:
                tips.append("Consider gaining more experience with the required technologies")
            if len(resume_skills) < 5:
                tips.append("Expand your skills section with more relevant technologies")
            tips.append("Quantify your achievements with specific metrics and numbers")
            tips.append("Use action verbs to start each bullet point")
            
            improvement_tips = "\n".join(f"• {tip}" for tip in tips)
        else:
            try:
                ai_response = model.generate_content(
                    RESUME_IMPROVEMENT_PROMPT.format(
                        jd_skills=jd_skills,
                        resume_skills=resume_skills,
                        missing_skills=missing
                    )
                )
                improvement_tips = ai_response.text
            except Exception as ai_error:
                print(f"AI generation error: {ai_error}")
                improvement_tips = f"AI generation failed: {str(ai_error)}"

        return {
            "match_percentage": match_percentage,
            "matched_skills": matched,
            "missing_skills": missing,
            "improvement_tips": improvement_tips
        }
    except Exception as e:
        print(f"Error comparing resume: {e}")
        return {
            "match_percentage": 0,
            "matched_skills": [],
            "missing_skills": jd_skills if jd_skills else [],
            "improvement_tips": f"Error generating comparison: {str(e)}"
        }

def generate_ai_tips(jd_text, missing_skills, model):
    prompt = resume_improvement_prompt(jd_text, missing_skills)

    response = model.generate_content(prompt)
    return response.text.strip()
