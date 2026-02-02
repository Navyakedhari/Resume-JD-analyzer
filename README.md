# Resume-JD Analyzer

A sophisticated, AI-powered web application that provides **personalized resume-job description analysis** with accurate matching scores, comprehensive skill gap analysis, and actionable improvement recommendations.

## 🎯 Overview

The Resume-JD Analyzer is an advanced tool that delivers **truly personalized analysis** based on the actual content of your resume and job description. Unlike generic analysis tools, it provides specific, contextual insights that change based on your unique resume-JD combination.

### ✨ Key Differentiators

- **🎯 Personalized Analysis**: Every resume-JD pair gets unique, specific recommendations
- **📊 Accurate Scoring**: No more false 100% scores - realistic matching based on actual content
- **🔍 Comprehensive Skill Database**: 100+ technologies across programming, cloud, DevOps, data science, and more
- **🎓 Multi-Dimensional Analysis**: Skills, experience, education, achievements, and keyword alignment
- **🤖 AI-Powered Insights**: Google Generative AI for contextual recommendations with smart fallbacks

## 🚀 Core Features

### 📋 Smart Resume Analysis
- **Advanced Skill Extraction**: Recognizes 100+ technologies with multiple aliases
- **Experience Level Detection**: Entry, Mid, Senior, Expert level identification
- **Education Analysis**: High School, Bachelor, Master, PhD level matching
- **Achievement Quantification**: Action verbs and measurable results detection
- **Keyword Alignment**: ATS optimization with specific terminology matching

### 🎯 Personalized Job Description Analysis
- **Full Text Processing**: Complete JD analysis, not just skill extraction
- **Requirement Identification**: Experience, education, and skill requirements
- **Priority Detection**: Core vs. optional skills classification
- **Context Understanding**: Industry-specific terminology recognition

### 📊 Comprehensive Matching Algorithm
- **Multi-Factor Scoring**:
  - Skill Matching (40% weight)
  - Experience Level Alignment (25% weight)
  - Education Requirements (15% weight)
  - Keyword Density (10% weight)
  - Achievements & Action Verbs (10% weight)
- **Grade-Based Evaluation**: A+ (90-100%) to F (0-49%) with color coding
- **Detailed Breakdown**: Visual progress bars for each scoring category

### 🎨 Modern User Experience
- **Glass-morphism Design**: Modern translucent UI with backdrop blur effects
- **Interactive Results**: Modal overlay with comprehensive analysis display
- **Visual Feedback**: Color-coded skill tags, progress bars, and animations
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices
- **Real-time Validation**: Character counting and input validation

### 🤖 AI Resume Rewriter
- **Contextual Improvement**: AI-powered resume section enhancement
- **Multi-Stage Processing**: Visual progress indicators with detailed status updates
- **Smart Fallbacks**: Graceful degradation when AI services are unavailable
- **Timeout Handling**: Extended 2-minute timeout with AbortController

## 🏗️ Technical Architecture

### Backend (FastAPI)
```
├── Framework: FastAPI with async support
├── AI Integration: Google Generative AI (Gemini)
├── Document Processing: pdfplumber for PDF parsing
├── Skill Database: 100+ technologies with aliases
├── Analysis Engine: Multi-dimensional scoring algorithms
└── Error Handling: Comprehensive exception management
```

### Frontend (Vanilla JavaScript)
```
├── No Framework Dependencies: Pure HTML5, CSS3, JavaScript
├── Modern CSS: Glass-morphism, animations, responsive design
├── File Upload API: Native browser file handling with drag & drop
├── Modal System: Custom overlay implementation
├── Real-time Updates: Dynamic content rendering
└── Error Handling: Robust API error management
```

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- Google Generative AI API key
- Modern web browser

### Quick Start (Recommended)

1. **Start Backend**:
   ```bash
   # Double-click this file
   start_backend.bat
   ```
   Backend starts on `http://127.0.0.1:8003`

2. **Start Frontend**:
   ```bash
   # Double-click this file
   start_frontend.bat
   ```
   Frontend opens on `http://127.0.0.1:5500`

3. **Open Application**:
   Navigate to `http://127.0.0.1:5500` in your browser

### Manual Setup

1. **Backend Setup**:
   ```bash
   cd backend
   pip install fastapi uvicorn python-multipart pdfplumber google-generativeai
   ```

2. **Environment Variables**:
   ```bash
   # Create .env file in backend directory
   echo "GOOGLE_API_KEY=your_gemini_api_key_here" > .env
   ```

3. **Start Backend**:
   ```bash
   python working_main.py
   ```

4. **Start Frontend**:
   ```bash
   cd frontend
   python -m http.server 5500
   ```

## 🎯 Usage Guide

### Step-by-Step Workflow

1. **Upload Resume**
   - Drag & drop or click to upload PDF/TXT files
   - Supported formats: PDF, TXT (Max 10MB)
   - Visual feedback confirms successful upload

2. **Add Job Description**
   - Paste complete job description (5000 character limit)
   - Real-time character counter with color warnings
   - Smart text validation

3. **Analyze & Review Results**
   - Click "Analyze Resume" for personalized analysis
   - Review comprehensive results in modal overlay
   - Explore detailed breakdowns and recommendations

### Understanding Your Results

#### 🎯 Match Summary
- **Personalized Context**: "Excellent match! Your resume aligns well with 8/10 required skills. Strong candidate for this position."
- **Dynamic Messaging**: Changes based on actual skill alignment percentage
- **Actionable Insights**: Specific to your resume-JD combination

#### 📊 Score Breakdown
- **Skill Matching**: Visual progress bar showing skill overlap
- **Experience Alignment**: Experience level comparison with gap analysis
- **Education Requirements**: Degree level matching with recommendations
- **Keyword Density**: ATS optimization score with missing keywords
- **Achievement Quality**: Action verb and quantifiable results analysis

#### 🎨 Visual Indicators
- **Grade Colors**: Green (A), Yellow-Green (B), Yellow (C), Orange (D), Red (F)
- **Skill Tags**: Green (matched), Red (missing) with hover effects
- **Priority Levels**: HIGH, MEDIUM, LOW recommendations with color coding

#### 💡 Personalized Recommendations
- **Critical Skills Gap**: "Missing 9 key skills: python, django, postgresql, aws, docker, kubernetes, rest, microservices, git"
- **Experience Gap**: "Significant experience gap: entry vs senior required"
- **Education Requirements**: "Education requirement: Master degree preferred"
- **Achievement Enhancement**: "Weak action verb usage: only 2 found"
- **Keyword Optimization**: "Poor keyword alignment: 30% match rate"

## 🔧 API Documentation

### Core Endpoints

| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| POST | `/analyze-jd` | Comprehensive job description analysis | `{jd: string}` |
| POST | `/upload-resume` | Resume upload and parsing | `file: UploadFile` |
| POST | `/compare` | Personalized resume-JD comparison | `jd_text: string, file: UploadFile` |
| POST | `/rewrite-resume` | AI-powered resume improvement | `{resume_text: string, jd: string}` |

### Response Examples

#### Compare Response
```json
{
  "match_score": 75.5,
  "grade": {
    "grade": "B",
    "interpretation": "Good Match",
    "color": "#84cc16"
  },
  "match_summary": "Good match with 6/9 skills aligned. Some gaps to address but promising candidate.",
  "matched_skills": ["python", "django", "postgresql"],
  "missing_skills": ["aws", "docker", "kubernetes"],
  "score_breakdown": {
    "skill_matching": {"score": 66.7, "weight": 40},
    "experience_matching": {"score": 80.0, "weight": 25},
    "education_matching": {"score": 85.0, "weight": 15},
    "keyword_density": {"score": 70.0, "weight": 10},
    "achievements": {"score": 60.0, "weight": 10}
  },
  "recommendations": [
    {
      "priority": "high",
      "category": "Critical Skills Gap",
      "message": "Missing 3 key skills: aws, docker, kubernetes",
      "action": "Focus on acquiring these skills through courses, projects, or certifications"
    }
  ],
  "resume_analysis": {
    "skills": ["python", "django", "postgresql"],
    "experience_level": "mid",
    "education_level": "bachelor",
    "action_verbs": ["developed", "implemented"],
    "quantifiable_achievements": ["3", "50%"]
  }
}
```

## 🎨 UI/UX Features

### Glass-morphism Design System
- **Backdrop Blur Effects**: Modern depth and visual hierarchy
- **Translucent Elements**: Semi-transparent cards with gradient backgrounds
- **Smooth Animations**: Cubic-bezier easing for natural interactions
- **Color Psychology**: Strategic color use for different score levels and priorities

### Interactive Components
- **Drag & Drop Upload**: Visual feedback during file operations
- **Progress Indicators**: Multi-stage AI processing with status messages
- **Hover Effects**: Scale, shadow, and color transitions on interactive elements
- **Modal System**: Focused result presentation with overlay backdrop

### Responsive Design
- **Mobile-First Approach**: Optimized for all screen sizes
- **Flexible Grid System**: Adaptive layout for different devices
- **Touch-Friendly Interface**: Large tap targets and gesture support
- **Performance Optimization**: Smooth animations across all devices

## 🧪 Testing & Quality Assurance

### Sample Test Data
The application includes comprehensive sample data for testing:

#### Sample Job Descriptions
- **Senior Python Developer** (High skills requirement)
- **Entry-Level Frontend Developer** (Low skills requirement)
- **Full Stack Developer** (Medium skills requirement)
- **DevOps Engineer** (Specialized skills)
- **Data Scientist** (Advanced technical skills)

#### Sample Resumes
- **Low-Skilled Candidate** (Basic computer skills)
- **Medium-Skilled Candidate** (Web development experience)
- **High-Skilled Python Developer** (Senior level experience)
- **DevOps Engineer** (Infrastructure expertise)

### Test Scenarios
1. **Poor Match**: Low-skilled resume + High-skilled JD → 15-25% score
2. **Good Match**: Medium-skilled resume + Relevant JD → 60-75% score
3. **Excellent Match**: High-skilled resume + Perfect JD → 85-95% score
4. **Cross-Domain**: Different skill domains → 30-50% score

## 🔍 Skill Database

### Comprehensive Coverage (100+ Skills)

#### Programming Languages
Python, Java, JavaScript, TypeScript, C++, C#, PHP, Ruby, Go, Rust, Swift, Kotlin, Scala

#### Web Technologies
HTML, CSS, React, Angular, Vue, jQuery, Bootstrap, Tailwind

#### Backend Frameworks
Flask, Django, FastAPI, Spring, Express, Laravel, Rails, ASP.NET

#### Databases
SQL, MongoDB, Redis, Elasticsearch, Oracle, SQL Server, Cassandra, DynamoDB

#### Cloud & DevOps
AWS, Azure, GCP, Docker, Kubernetes, Jenkins, GitLab, Terraform, Ansible

#### Tools & Technologies
Git, Linux, Windows, macOS, Bash, PowerShell

#### Data & Analytics
Excel, Tableau, Power BI, Spark, Hadoop, Airflow

#### Testing
JUnit, Pytest, Selenium, Cypress, Jest, Mocha

#### Mobile Development
Android, iOS, React Native, Flutter

#### AI/ML
TensorFlow, PyTorch, Scikit-learn, Keras

#### Other Skills
REST, GraphQL, Microservices, Agile, DevOps, Security, UI/UX, Testing, Monitoring

## ⚙️ Configuration

### Environment Variables
```bash
GOOGLE_API_KEY=your_gemini_api_key_here
```

### Skill Customization
Update `SKILL_ALIASES` in `backend/working_main.py`:
```python
SKILL_ALIASES = {
    "python": ["python", "python3", "python 3", "py"],
    "javascript": ["javascript", "js", "nodejs", "node.js", "node"],
    # Add more skill aliases as needed
}
```

### Scoring Weights
Adjust scoring weights in `calculate_comprehensive_score()`:
```python
# Skill Matching (40% weight)
# Experience Level Matching (25% weight)
# Education Requirements (15% weight)
# Keyword Density (10% weight)
# Action Verbs and Achievements (10% weight)
```

## 🐛 Troubleshooting

### Common Issues & Solutions

1. **Backend Connection Errors**
   - ✅ Ensure backend is running on port 8003
   - ✅ Check `start_backend.bat` is working
   - ✅ Verify no firewall blocking the connection

2. **File Upload Problems**
   - ✅ Check file format (PDF/TXT only)
   - ✅ Verify file size (< 10MB)
   - ✅ Ensure file is not password-protected

3. **Analysis Errors**
   - ✅ Verify Google API key is valid and has quota
   - ✅ Check internet connection for AI API access
   - ✅ Restart backend server if necessary

4. **Generic Results Issue**
   - ✅ Ensure you're using full job description text
   - ✅ Check that resume content is properly extracted
   - ✅ Verify skill extraction is working correctly

5. **Performance Issues**
   - ✅ Clear browser cache (Ctrl+Shift+R)
   - ✅ Check browser console for JavaScript errors
   - ✅ Verify CSS files are loading correctly

### Debug Mode
Enable detailed logging in `backend/working_main.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📁 Project Structure

```
Job-assistant/
├── backend/
│   ├── working_main.py              # FastAPI application with comprehensive analysis
│   ├── requirements.txt             # Python dependencies
│   ├── .env                         # Environment variables (GOOGLE_API_KEY)
│   └── uploads/                     # Temporary file storage
├── frontend/
│   ├── index.html                   # Main HTML with modern UI components
│   ├── style.css                    # Glass-morphism CSS with animations
│   └── script.js                    # JavaScript with comprehensive functionality
├── sample_jds.txt                   # Sample job descriptions for testing
├── sample_resumes.txt               # Sample resumes for testing
├── test_personalization.md          # Personalization testing guide
├── start_backend.bat                # Backend startup script
├── start_frontend.bat               # Frontend startup script
└── README.md                        # This comprehensive documentation
```

## 🚀 Development & Contributing

### Adding New Features

1. **Backend Enhancements**
   - Add new analysis algorithms in `working_main.py`
   - Expand skill database with new technologies
   - Implement additional AI providers

2. **Frontend Improvements**
   - Enhance UI components in HTML/CSS
   - Add new JavaScript functionality
   - Improve animations and micro-interactions

3. **Integration Features**
   - Add new file format support (DOCX, RTF)
   - Implement export functionality
   - Create user accounts and history

### Code Quality Standards
- **Modular Design**: Separated concerns between frontend and backend
- **Error Handling**: Comprehensive exception management
- **Performance**: Optimized for speed and responsiveness
- **Accessibility**: WCAG compliant design patterns
- **Documentation**: Clear, comprehensive code comments

### Testing Guidelines
- Test with different resume-JD combinations
- Verify personalized recommendations are accurate
- Check scoring algorithm produces realistic results
- Ensure UI is responsive across devices

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Support

For issues and questions:
1. Check the troubleshooting section above
2. Review the sample data and testing guides
3. Search existing issues in the repository
4. Create a new issue with detailed information including:
   - Resume content (sanitized)
   - Job description content
   - Expected vs. actual results
   - Browser and environment details

## 🙏 Acknowledgments

- **Google Generative AI** for powering the intelligent analysis engine
- **FastAPI** for the robust and high-performance backend framework
- **Modern CSS Techniques** for the beautiful glass-morphism UI
- **Open Source Community** for inspiration, tools, and best practices

---

**🎯 Note**: This application provides personalized, accurate analysis based on actual resume and job description content. It's designed to be a genuine tool for job seekers to optimize their resumes for specific opportunities. The AI-powered insights help users understand their strengths and identify areas for improvement with specific, actionable recommendations.

**🔐 Privacy**: Your resume data is processed locally and not stored permanently. Upload files are temporarily processed and deleted automatically.