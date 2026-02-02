JD_SUMMARY_PROMPT = """
You are a career assistant.

Summarize the following job description into:
1. Role Summary
2. Required Skills
3. Tools / Technologies
4. ATS Keywords

Job Description:
{jd}
"""

RESUME_IMPROVEMENT_PROMPT = """
You are an ATS resume expert.

Job Skills:
{jd_skills}

Resume Skills:
{resume_skills}

Missing Skills:
{missing_skills}

Give clear resume improvement tips in bullet points.
"""

def resume_improvement_prompt(jd_text, missing_skills):
    skills = ", ".join(missing_skills) if missing_skills else "None"

    return f"""
You are an ATS resume expert.

Job Description:
{jd_text}

Missing Skills:
{skills}

Task:
Give 5 concise, actionable resume improvement tips.
Each tip must:
- Start with an action verb
- Be practical and realistic
- Focus on backend Python roles
- Avoid generic advice

Return the tips as bullet points.
"""
