// Add event listener when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
  const resumeInput = document.getElementById("resume");
  if (resumeInput) {
    resumeInput.addEventListener('change', function() {
      console.log("File input change event triggered");
      handleFileSelect(this);
    });
  }

  // Character counter for job description
  const jdTextarea = document.getElementById("jd");
  const charCount = document.getElementById("charCount");
  
  if (jdTextarea && charCount) {
    jdTextarea.addEventListener('input', function() {
      const currentLength = this.value.length;
      charCount.textContent = currentLength;
      
      // Update counter color based on length
      if (currentLength > 4500) {
        charCount.style.color = '#e53e3e';
      } else if (currentLength > 4000) {
        charCount.style.color = '#ed8936';
      } else {
        charCount.style.color = '#718096';
      }
    });
  }

  // Add drag and drop functionality
  const fileLabel = document.getElementById("fileLabel");
  
  if (fileLabel && resumeInput) {
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
      fileLabel.addEventListener(eventName, preventDefaults, false);
    });
    
    function preventDefaults(e) {
      e.preventDefault();
      e.stopPropagation();
    }
    
    ['dragenter', 'dragover'].forEach(eventName => {
      fileLabel.addEventListener(eventName, highlight, false);
    });
    
    ['dragleave', 'drop'].forEach(eventName => {
      fileLabel.addEventListener(eventName, unhighlight, false);
    });
    
    function highlight(e) {
      fileLabel.classList.add('drag-over');
    }
    
    function unhighlight(e) {
      fileLabel.classList.remove('drag-over');
    }
    
    fileLabel.addEventListener('drop', handleDrop, false);
    
    function handleDrop(e) {
      const dt = e.dataTransfer;
      const files = dt.files;
      resumeInput.files = files;
      handleFileSelect(resumeInput);
    }
  }
});

function handleFileSelect(input) {
  console.log("handleFileSelect called");
  const file = input.files[0];
  const fileInfo = document.getElementById("fileInfo");
  const fileName = document.getElementById("fileName");
  const fileSize = document.getElementById("fileSize");
  const fileLabel = document.getElementById("fileLabel");

  console.log("Elements found:", {
    file: !!file,
    fileInfo: !!fileInfo,
    fileName: !!fileName,
    fileSize: !!fileSize,
    fileLabel: !!fileLabel
  });

  if (file) {
    // Show file info
    fileName.textContent = file.name;
    fileSize.textContent = formatFileSize(file.size);
    fileInfo.style.display = "flex";
    
    // Update file label to show success state
    fileLabel.classList.add("has-file");
    fileLabel.querySelector(".file-text").textContent = "File selected successfully";
    fileLabel.querySelector(".file-icon").textContent = "✅";
    
    console.log("File uploaded:", file.name, "Size:", formatFileSize(file.size));
  } else {
    // Hide file info
    fileInfo.style.display = "none";
    
    // Reset file label
    fileLabel.classList.remove("has-file");
    fileLabel.querySelector(".file-text").textContent = "Choose file or drag and drop";
    fileLabel.querySelector(".file-icon").textContent = "📄";
  }
}

function removeFile() {
  const fileInput = document.getElementById("resume");
  const fileInfo = document.getElementById("fileInfo");
  const fileLabel = document.getElementById("fileLabel");

  // Clear the file input
  fileInput.value = "";
  
  // Hide file info
  fileInfo.style.display = "none";
  
  // Reset file label
  fileLabel.classList.remove("has-file");
  fileLabel.querySelector(".file-text").textContent = "Choose file or drag and drop";
  fileLabel.querySelector(".file-icon").textContent = "📄";
  
  console.log("File removed");
}

function formatFileSize(bytes) {
  if (bytes === 0) return '0 Bytes';
  
  const k = 1024;
  const sizes = ['Bytes', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

async function analyze() {
  const jdText = document.getElementById("jd").value;
  const resumeFile = document.getElementById("resume").files[0];

  if (!jdText || !resumeFile) {
    alert("Please provide both Job Description and Resume");
    return;
  }

  // Show loading state
  const analyzeBtn = document.getElementById("analyzeBtn");
  const btnText = analyzeBtn.querySelector(".btn-text");
  const btnLoader = analyzeBtn.querySelector(".btn-loader");
  
  analyzeBtn.disabled = true;
  btnText.style.display = "none";
  btnLoader.style.display = "block";

  try {
    // Check if backend is available
    const healthCheck = await fetch("http://127.0.0.1:8003/", { 
      method: "GET",
      signal: AbortSignal.timeout(5000) // 5 second timeout
    });
    
    if (!healthCheck.ok) {
      throw new Error("Backend server is not responding properly");
    }

    // STEP 1: Upload and extract resume
    const formData = new FormData();
    formData.append('file', resumeFile);
    
    const uploadResponse = await fetch("http://127.0.0.1:8003/upload-resume", {
      method: "POST",
      body: formData,
      signal: AbortSignal.timeout(30000) // 30 second timeout
    });

    if (!uploadResponse.ok) {
      const errorData = await uploadResponse.json().catch(() => ({}));
      throw new Error(`Resume upload failed: ${uploadResponse.status} ${uploadResponse.statusText}${errorData.detail ? ' - ' + errorData.detail : ''}`);
    }

    const uploadData = await uploadResponse.json();
    console.log("Resume uploaded:", uploadData);

    // STEP 2: Analyze JD
    const jdResponse = await fetch("http://127.0.0.1:8003/analyze-jd", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ jd: jdText }),
      signal: AbortSignal.timeout(30000) // 30 second timeout
    });

    if (!jdResponse.ok) {
      const errorData = await jdResponse.json().catch(() => ({}));
      throw new Error(`JD analysis failed: ${jdResponse.status} ${jdResponse.statusText}${errorData.detail ? ' - ' + errorData.detail : ''}`);
    }

    const jdData = await jdResponse.json();
    console.log("JD Analysis Result:", jdData.analysis);

    // STEP 3: Compare resume with JD
    const compareFormData = new FormData();
    compareFormData.append('file', resumeFile);
    
    const compareResponse = await fetch(`http://127.0.0.1:8003/compare?jd_text=${encodeURIComponent(jdText)}`, {
      method: "POST",
      body: compareFormData,
      signal: AbortSignal.timeout(30000) // 30 second timeout
    });

    if (!compareResponse.ok) {
      const errorData = await compareResponse.json().catch(() => ({}));
      throw new Error(`Comparison failed: ${compareResponse.status} ${compareResponse.statusText}${errorData.detail ? ' - ' + errorData.detail : ''}`);
    }

    const result = await compareResponse.json();
    console.log("Comparison Result:", result);

    // Display results in the new UI
    displayResults(result);

  } catch (error) {
    console.error("Analysis error:", error);
    
    let errorMessage = error.message;
    
    if (error.name === 'AbortError') {
      errorMessage = "Request timed out. Please try again.";
    } else if (error.message.includes('Failed to fetch') || error.message.includes('ERR_CONNECTION_REFUSED')) {
      errorMessage = "Cannot connect to the backend server. Please make sure the server is running on http://127.0.0.1:8003\n\nTo start the server:\n1. Open terminal/command prompt\n2. Navigate to: cd 'C:\\Users\\J SRIVALLI\\Desktop\\Job assistant\\backend'\n3. Run: python working_main.py";
    }
    
    alert(`Error: ${errorMessage}\n\nCheck the browser console (F12) for more details.`);
  } finally {
    // Reset button state
    analyzeBtn.disabled = false;
    btnText.style.display = "block";
    btnLoader.style.display = "none";
  }
}

function displayResults(result) {
  // Show modal overlay
  const modalOverlay = document.getElementById("modalOverlay");
  modalOverlay.classList.add("active");

  // Update match score with grade
  const matchScore = document.getElementById("matchScore");
  const scoreGrade = document.getElementById("scoreGrade");
  const scoreInterpretation = document.getElementById("scoreInterpretation");
  
  matchScore.textContent = result.match_score + "%";
  
  if (result.grade) {
    scoreGrade.textContent = result.grade.grade;
    scoreGrade.style.color = result.grade.color;
    scoreInterpretation.textContent = result.grade.interpretation;
    scoreInterpretation.style.color = result.grade.color;
  }

  // Display personalized match summary
  if (result.match_summary) {
    const summaryElement = document.getElementById("matchSummary");
    if (summaryElement) {
      summaryElement.textContent = result.match_summary;
      summaryElement.style.display = "block";
    }
  }

  // Update matched and missing skills
  const matchedSkills = document.getElementById("matchedSkills");
  const missingSkills = document.getElementById("missingSkills");

  matchedSkills.innerHTML = "";
  missingSkills.innerHTML = "";

  const matchedSkillsList = result.matched_skills || [];
  const missingSkillsList = result.missing_skills || [];

  if (matchedSkillsList.length > 0) {
    matchedSkillsList.forEach(skill => {
      const skillTag = document.createElement("span");
      skillTag.className = "skill-tag matched";
      skillTag.textContent = skill;
      matchedSkills.appendChild(skillTag);
    });
  } else {
    matchedSkills.innerHTML = '<span class="no-data">No matching skills found</span>';
  }

  if (missingSkillsList.length > 0) {
    missingSkillsList.forEach(skill => {
      const skillTag = document.createElement("span");
      skillTag.className = "skill-tag missing";
      skillTag.textContent = skill;
      missingSkills.appendChild(skillTag);
    });
  } else {
    missingSkills.innerHTML = '<span class="no-data">No missing skills - great match!</span>';
  }

  // Update improvement tips with personalized recommendations
  const improvementTips = document.getElementById("improvementTips");
  improvementTips.innerHTML = "";

  // Use personalized recommendations if available
  const recommendations = result.recommendations || [];
  const tips = result.improvement_tips || [];

  if (recommendations.length > 0) {
    recommendations.forEach(rec => {
      const tipItem = document.createElement("div");
      tipItem.className = `tip-item ${rec.priority}`;
      
      const tipHeader = document.createElement("div");
      tipHeader.className = "tip-header";
      tipHeader.innerHTML = `
        <span class="tip-category">${rec.category}</span>
        <span class="tip-priority">${rec.priority.toUpperCase()}</span>
      `;
      
      const tipMessage = document.createElement("div");
      tipMessage.className = "tip-message";
      tipMessage.textContent = rec.message;
      
      const tipAction = document.createElement("div");
      tipAction.className = "tip-action";
      tipAction.textContent = rec.action;
      
      tipItem.appendChild(tipHeader);
      tipItem.appendChild(tipMessage);
      tipItem.appendChild(tipAction);
      improvementTips.appendChild(tipItem);
    });
  } else {
    // Fallback to simple tips
    if (typeof tips === 'string') {
      tips.split('\n').forEach(tip => {
        if (tip.trim()) {
          const tipItem = document.createElement("div");
          tipItem.className = "tip-item";
          tipItem.textContent = tip.replace('•', '').trim();
          improvementTips.appendChild(tipItem);
        }
      });
    }
  }

  // Display score breakdown if available
  if (result.score_breakdown) {
    displayScoreBreakdown(result.score_breakdown);
  }

  // Display analysis details if available
  if (result.resume_analysis && result.jd_analysis) {
    displayAnalysisDetails(result.resume_analysis, result.jd_analysis);
  }

  // Set JD text for resume rewriter
  const jdText = document.getElementById("jd").value;
  const resumeSection = document.getElementById("resumeSection");
  if (jdText.trim()) {
    resumeSection.placeholder = "Paste a bullet point or section from your resume... (AI will optimize it for this job)";
  }
}

function displayAnalysisDetails(resumeAnalysis, jdAnalysis) {
  // Display resume analysis details
  const resumeDetailsElement = document.getElementById("resumeAnalysisDetails");
  if (resumeDetailsElement) {
    resumeDetailsElement.innerHTML = `
      <div class="analysis-item">
        <strong>Experience Level:</strong> ${resumeAnalysis.experience_level || 'Not detected'}
      </div>
      <div class="analysis-item">
        <strong>Education Level:</strong> ${resumeAnalysis.education_level || 'Not detected'}
      </div>
      <div class="analysis-item">
        <strong>Action Verbs:</strong> ${resumeAnalysis.action_verbs?.length || 0}
      </div>
      <div class="analysis-item">
        <strong>Quantifiable Achievements:</strong> ${resumeAnalysis.quantifiable_achievements?.length || 0}
      </div>
    `;
  }

  // Display JD analysis details
  const jdDetailsElement = document.getElementById("jdAnalysisDetails");
  if (jdDetailsElement) {
    jdDetailsElement.innerHTML = `
      <div class="analysis-item">
        <strong>Required Experience:</strong> ${jdAnalysis.experience_level || 'Not specified'}
      </div>
      <div class="analysis-item">
        <strong>Required Education:</strong> ${jdAnalysis.education_level || 'Not specified'}
      </div>
      <div class="analysis-item">
        <strong>Total Skills Required:</strong> ${jdAnalysis.skills?.length || 0}
      </div>
    `;
  }
}

function displayScoreBreakdown(breakdown) {
  // Create score breakdown display if element exists
  const breakdownContainer = document.getElementById("scoreBreakdown");
  if (!breakdownContainer) return;

  breakdownContainer.innerHTML = "";

  Object.entries(breakdown).forEach(([category, data]) => {
    const breakdownItem = document.createElement("div");
    breakdownItem.className = "breakdown-item";
    
    const categoryLabel = document.createElement("div");
    categoryLabel.className = "category-label";
    categoryLabel.textContent = category.replace('_', ' ').toUpperCase();
    
    const scoreBar = document.createElement("div");
    scoreBar.className = "score-bar";
    
    const scoreFill = document.createElement("div");
    scoreFill.className = "score-fill";
    scoreFill.style.width = `${data.score}%`;
    scoreFill.style.backgroundColor = getScoreColor(data.score);
    
    const scoreText = document.createElement("div");
    scoreText.className = "score-text";
    scoreText.textContent = `${data.score}% (${data.weight}% weight)`;
    
    scoreBar.appendChild(scoreFill);
    breakdownItem.appendChild(categoryLabel);
    breakdownItem.appendChild(scoreBar);
    breakdownItem.appendChild(scoreText);
    breakdownContainer.appendChild(breakdownItem);
  });
}

function getScoreColor(score) {
  if (score >= 80) return '#22c55e';
  if (score >= 60) return '#84cc16';
  if (score >= 40) return '#eab308';
  if (score >= 20) return '#f97316';
  return '#ef4444';
}

function closeModal() {
  const modalOverlay = document.getElementById("modalOverlay");
  modalOverlay.classList.remove("active");
}

// Close modal when clicking outside the results
document.addEventListener('DOMContentLoaded', function() {
  const modalOverlay = document.getElementById("modalOverlay");
  
  modalOverlay.addEventListener('click', function(e) {
    if (e.target === modalOverlay) {
      closeModal();
    }
  });

  // Close modal with Escape key
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
      closeModal();
    }
  });
});

// Resume Rewriter Functionality
async function rewriteResume() {
  const resumeSection = document.getElementById("resumeSection").value.trim();
  const jdText = document.getElementById("jd").value.trim();
  const rewriteBtn = document.getElementById("rewriteBtn");
  const btnText = rewriteBtn.querySelector(".btn-text");
  const btnLoader = rewriteBtn.querySelector(".btn-loader");
  const progressContainer = document.getElementById("aiProgressContainer");
  const progressBar = document.getElementById("aiProgressBar");
  const statusMessage = document.getElementById("aiStatusMessage");
  
  if (!resumeSection) {
    alert("Please paste a section of your resume to rewrite.");
    return;
  }
  
  if (!jdText) {
    alert("Please add a job description first to get targeted improvements.");
    return;
  }
  
  // Show loading state with AI indication
  rewriteBtn.disabled = true;
  rewriteBtn.classList.add("processing");
  btnText.style.display = "none";
  btnLoader.style.display = "block";
  btnLoader.textContent = "🤖 AI is analyzing...";
  
  // Show progress elements
  progressContainer.style.display = "block";
  progressBar.style.width = "10%";
  statusMessage.textContent = "Initializing AI engine...";
  statusMessage.classList.add("show");
  
  try {
    // Check if backend is available
    const healthCheck = await fetch("http://127.0.0.1:8003/", { 
      method: "GET",
      signal: AbortSignal.timeout(5000) // 5 second timeout
    });
    
    if (!healthCheck.ok) {
      throw new Error("Backend server is not responding properly");
    }
    
    // Update loading text to show AI processing
    btnLoader.textContent = "✨ AI is rewriting...";
    progressBar.style.width = "25%";
    statusMessage.textContent = "Analyzing job requirements and skills...";
    
    // Create a controller for the main request (longer timeout for AI)
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 120000); // 2 minutes timeout
    
    // Start a progress indicator
    let progressStage = 0;
    const progressStages = [
      { text: "✨ AI is rewriting...", progress: 40, status: "Extracting key skills and requirements..." },
      { text: "🧠 AI is optimizing content...", progress: 60, status: "Optimizing language and impact..." },
      { text: "⚡ AI is enhancing impact...", progress: 80, status: "Adding quantifiable achievements..." },
      { text: "🎯 AI is finalizing results...", progress: 95, status: "Finalizing improvements..." }
    ];
    
    const progressInterval = setInterval(() => {
      if (progressStage < progressStages.length) {
        const stage = progressStages[progressStage];
        btnLoader.textContent = stage.text;
        progressBar.style.width = stage.progress + "%";
        statusMessage.textContent = stage.status;
        progressStage++;
      }
    }, 8000); // Change stage every 8 seconds
    
    const response = await fetch("http://127.0.0.1:8003/rewrite-resume", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        resume_text: resumeSection,
        jd: jdText
      }),
      signal: controller.signal
    });
    
    // Clear the progress indicator and timeout
    clearTimeout(timeoutId);
    clearInterval(progressInterval);
    
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(`Rewrite failed: ${response.status} ${response.statusText}${errorData.detail ? ' - ' + errorData.detail : ''}`);
    }
    
    // Update loading text to show final processing
    btnLoader.textContent = "🎯 Processing results...";
    progressBar.style.width = "100%";
    statusMessage.textContent = "AI processing complete! Preparing results...";
    
    // Add a small delay for better UX
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    const result = await response.json();
    displayRewriterResult(result);
    
  } catch (error) {
    console.error("Rewrite error:", error);
    
    // Show error state
    progressBar.style.width = "0%";
    progressBar.style.background = "linear-gradient(90deg, #e53e3e 0%, #c53030 100%)";
    statusMessage.textContent = "AI processing failed. Please try again.";
    statusMessage.style.color = "#e53e3e";
    
    let errorMessage = error.message;
    
    if (error.name === 'AbortError' || error.name === 'TimeoutError') {
      errorMessage = "AI processing is taking longer than expected. This can happen with complex content. Please try again with a shorter text section, or wait a moment and retry.";
    } else if (error.message.includes('Failed to fetch') || error.message.includes('ERR_CONNECTION_REFUSED')) {
      errorMessage = "Cannot connect to the backend server. Please make sure the server is running on http://127.0.0.1:8003\n\nTo start the server:\n1. Open terminal/command prompt\n2. Navigate to: cd 'C:\\Users\\J SRIVALLI\\Desktop\\Job assistant\\backend'\n3. Run: python working_main.py";
    }
    
    alert(`Error: ${errorMessage}\n\nCheck the browser console (F12) for more details.`);
  } finally {
    // Reset button state
    rewriteBtn.disabled = false;
    rewriteBtn.classList.remove("processing");
    btnText.style.display = "block";
    btnLoader.style.display = "none";
    btnLoader.textContent = "Rewriting...";
    
    // Hide progress elements after a delay
    setTimeout(() => {
      progressContainer.style.display = "none";
      statusMessage.classList.remove("show");
      statusMessage.style.color = "#667eea";
      progressBar.style.background = "linear-gradient(90deg, #48bb78 0%, #38a169 50%, #667eea 100%)";
    }, 2000);
  }
}

function displayRewriterResult(result) {
  const rewriterResult = document.getElementById("rewriterResult");
  const originalText = document.getElementById("originalText");
  const rewrittenText = document.getElementById("rewrittenText");
  const improvementSummary = document.getElementById("improvementSummary");
  
  // Clean and format the original text
  const cleanOriginal = formatResumeText(result.original_text);
  originalText.textContent = cleanOriginal;
  
  // Clean and format the rewritten text
  let cleanRewritten = result.rewritten_text;
  
  // Remove common AI response artifacts and format properly
  cleanRewritten = cleanRewritten
    .replace(/^IMPROVED VERSION.*?$/gm, '')
    .replace(/^SUGGESTED ENHANCEMENTS.*?$/gm, '')
    .replace(/^•.*$/gm, '')
    .replace(/^\s*[-*•]\s*/gm, '')
    .replace(/^\s*\d+\.\s*/gm, '')
    .replace(/^\s*[a-zA-Z]\)\s*/gm, '')
    .replace(/^\s*\[\s*\d+\s*\]\s*/gm, '')
    .replace(/^\s*\(\s*\d+\s*\)\s*/gm, '')
    .replace(/^\s*\[\s*[a-zA-Z]\s*\]\s*/gm, '')
    .replace(/^\s*\(\s*[a-zA-Z]\s*\)\s*/gm, '')
    .replace(/^(Please|Here|The|This|Your|Based).*$/gm, '')
    .replace(/^(Note|Important|Remember).*$/gm, '')
    .replace(/^(Return only|Only return).*$/gm, '')
    .replace(/^.*rewritten resume text.*$/gi, '')
    .replace(/^.*resume section.*$/gi, '')
    .replace(/^.*job requirements.*$/gi, '')
    .replace(/^.*match the.*$/gi, '')
    .replace(/^.*professional tone.*$/gi, '')
    .replace(/^.*action verbs.*$/gi, '')
    .replace(/^.*quantify.*$/gi, '')
    .replace(/^.*naturally.*$/gi, '')
    .trim();
  
  // Split into lines and clean each line
  const lines = cleanRewritten.split('\n').filter(line => {
    const trimmed = line.trim();
    return trimmed.length > 0 && 
           !trimmed.match(/^(please|here|note|important|remember|return|only|based|the|this|your)/i) &&
           !trimmed.match(/^(skills|experience|projects|education|summary)/i) &&
           trimmed.length > 3;
  });
  
  // Format bullet points properly
  const formattedLines = lines.map(line => {
    const trimmed = line.trim();
    
    // Convert common bullet patterns to consistent format
    if (trimmed.match(/^[-*•]/) || trimmed.match(/^\d+\./) || trimmed.match(/^[a-zA-Z]\)/)) {
      return '• ' + trimmed.replace(/^[-*•]\s*|^\d+\.\s*|^[a-zA-Z]\)\s*/, '');
    }
    
    // If it looks like a bullet point but doesn't have one, add it
    if (trimmed.length > 10 && !trimmed.match(/[.!?]$/) && !trimmed.includes(':')) {
      return '• ' + trimmed;
    }
    
    return trimmed;
  });
  
  // Join lines with proper spacing
  const finalText = formattedLines.join('\n\n');
  rewrittenText.textContent = finalText;
  
  // Create improvement summary
  const summaryHtml = `
    <h4>🎯 Improvements Made</h4>
    <ul>
      <li>Incorporated missing skills: ${result.missing_skills.join(", ") || "None"}</li>
      <li>Enhanced action verbs and impact statements</li>
      <li>Aligned with job description terminology</li>
      <li>Improved ATS keyword optimization</li>
      <li>Professional tone and structure</li>
    </ul>
    <div style="margin-top: 12px; padding: 12px; background: rgba(72, 187, 120, 0.1); border-radius: 8px;">
      <strong>Match Analysis:</strong> Found ${result.match_analysis.resume_skills.length} skills in your resume vs ${result.match_analysis.jd_skills.length} skills required. ${result.match_analysis.missing_count} skills added.
    </div>
  `;
  
  improvementSummary.innerHTML = summaryHtml;
  
  // Show the result section
  rewriterResult.style.display = "block";
  
  // Scroll to the rewriter result
  rewriterResult.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function formatResumeText(text) {
  // Clean and format resume text for better display
  return text
    .replace(/\s+/g, ' ')  // Replace multiple spaces with single space
    .replace(/\n+/g, '\n')  // Replace multiple newlines with single newline
    .trim();
}

function copyRewrittenText() {
  const rewrittenText = document.getElementById("rewrittenText").textContent;
  
  navigator.clipboard.writeText(rewrittenText).then(() => {
    // Show success feedback
    const copyBtn = event.target;
    const originalText = copyBtn.textContent;
    copyBtn.textContent = "✅ Copied!";
    copyBtn.style.background = "#48bb78";
    
    setTimeout(() => {
      copyBtn.textContent = originalText;
      copyBtn.style.background = "#667eea";
    }, 2000);
  }).catch(err => {
    console.error("Failed to copy text: ", err);
    alert("Failed to copy text. Please copy manually.");
  });
}
