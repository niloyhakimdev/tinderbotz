document.addEventListener("DOMContentLoaded", () => {
  // Navigation Tabs
  const navItems = document.querySelectorAll(".nav-item");
  const tabContents = document.querySelectorAll(".tab-content");
  const tabTitle = document.getElementById("current-tab-title");
  const tabDesc = document.getElementById("current-tab-desc");

  const tabMeta = {
    dashboard: { title: "Dashboard Overview", desc: "Monitor live stats, scheduled posts, and background automation tasks." },
    campaign: { title: "Quick Multi-Platform Publisher", desc: "Broadcast your photo & Snapchat CTA to X, Instagram, and Reddit simultaneously." },
    book: { title: "Comprehensive Caption Book 📖", desc: "Browse, search, and 1-click select high-converting marketing captions & Reddit hooks." },
    engager: { title: "Targeted Hashtag Auto-Engager", desc: "Interact with USA users by liking recent posts to drive profile clicks." },
    settings: { title: "Persona & Settings", desc: "Configure your outreach details, Snapchat ID, and safety limits." }
  };

  navItems.forEach(item => {
    item.addEventListener("click", () => {
      const tabKey = item.getAttribute("data-tab");
      navItems.forEach(n => n.classList.remove("active"));
      tabContents.forEach(t => t.classList.remove("active"));

      item.classList.add("active");
      document.getElementById(`tab-${tabKey}`).classList.add("active");

      if (tabMeta[tabKey]) {
        tabTitle.textContent = tabMeta[tabKey].title;
        tabDesc.textContent = tabMeta[tabKey].desc;
      }
    });
  });

  // Load Config & Templates
  let currentConfig = {};
  async function loadConfig() {
    try {
      const res = await fetch("/api/config");
      currentConfig = await res.json();

      // Update Persona Badge
      const persona = currentConfig.persona || {};
      document.getElementById("badge-persona-name").textContent = persona.name || "Amelia";
      document.getElementById("badge-persona-snap").textContent = `👻 ${persona.snapchat_username || 'amelia99x'}`;

      // Update Form Fields
      document.getElementById("setting-name").value = persona.name || "Amelia";
      document.getElementById("setting-snap").value = persona.snapchat_username || "amelia99x";
      document.getElementById("setting-city").value = persona.city || "Los Angeles, CA";
      document.getElementById("setting-age").value = persona.age || 21;

      // Populate Templates Menu
      const templateMenu = document.getElementById("template-menu");
      templateMenu.innerHTML = "";
      const templates = currentConfig.caption_templates || [];
      templates.forEach(tpl => {
        const item = document.createElement("div");
        item.className = "template-item";
        const formatted = tpl.replace("{snap}", persona.snapchat_username || "amelia99x");
        item.textContent = formatted;
        item.addEventListener("click", () => {
          document.getElementById("campaign-text").value = formatted;
          templateMenu.classList.remove("show");
        });
        templateMenu.appendChild(item);
      });

      // Load Caption Book
      loadCaptionBook();

    } catch (e) {
      console.error("Error loading config:", e);
    }
  }

  // Load and Render Caption Book
  async function loadCaptionBook() {
    try {
      const res = await fetch("/api/captions/book");
      const bookData = await res.json();

      const filterContainer = document.getElementById("book-category-buttons");
      const cardContainer = document.getElementById("caption-book-container");
      filterContainer.innerHTML = "";
      cardContainer.innerHTML = "";

      // Add "All" filter button
      const allBtn = document.createElement("button");
      allBtn.className = "btn-filter active";
      allBtn.textContent = "All Categories";
      allBtn.addEventListener("click", () => {
        document.querySelectorAll(".btn-filter").forEach(b => b.classList.remove("active"));
        allBtn.classList.add("active");
        renderCards("all");
      });
      filterContainer.appendChild(allBtn);

      // Add category filter buttons
      Object.keys(bookData).forEach(catKey => {
        const catBtn = document.createElement("button");
        catBtn.className = "btn-filter";
        catBtn.textContent = bookData[catKey].name;
        catBtn.addEventListener("click", () => {
          document.querySelectorAll(".btn-filter").forEach(b => b.classList.remove("active"));
          catBtn.classList.add("active");
          renderCards(catKey);
        });
        filterContainer.appendChild(catBtn);
      });

      function renderCards(filter) {
        cardContainer.innerHTML = "";
        Object.keys(bookData).forEach(catKey => {
          if (filter !== "all" && filter !== catKey) return;

          const cat = bookData[catKey];
          cat.items.forEach(item => {
            const card = document.createElement("div");
            card.className = "book-card";
            card.innerHTML = `
              <span class="book-card-category">${cat.name}</span>
              <p class="book-card-text">${item.caption}</p>
              <div class="book-card-reddit">Reddit Hook: ${item.reddit_title}</div>
              <div class="book-card-footer">
                <button class="btn btn-sm btn-primary btn-use-caption">
                  <i class="fa-solid fa-check"></i> Use This Template
                </button>
              </div>
            `;

            card.querySelector(".btn-use-caption").addEventListener("click", () => {
              document.getElementById("campaign-text").value = item.caption;
              document.getElementById("campaign-reddit-title").value = item.reddit_title;
              document.querySelector('[data-tab="campaign"]').click();
              const txtArea = document.getElementById("campaign-text");
              txtArea.scrollIntoView({ behavior: "smooth", block: "center" });
            });

            cardContainer.appendChild(card);
          });
        });
      }

      renderCards("all");

    } catch (e) {
      console.error("Error loading caption book:", e);
    }
  }

  // Template Dropdown Toggle
  const btnToggleTpl = document.getElementById("btn-toggle-templates");
  const templateMenu = document.getElementById("template-menu");
  btnToggleTpl.addEventListener("click", () => {
    templateMenu.classList.toggle("show");
  });

  document.addEventListener("click", (e) => {
    if (!btnToggleTpl.contains(e.target) && !templateMenu.contains(e.target)) {
      templateMenu.classList.remove("show");
    }
  });

  // Open Unified 1-Time Login Browser
  async function triggerOpenLoginBrowser() {
    try {
      await fetch("/api/browser/open-login", { method: "POST" });
      document.querySelector('[data-tab="dashboard"]').click();
    } catch (err) {
      alert("Error opening login browser: " + err);
    }
  }

  document.getElementById("btn-open-login-browser").addEventListener("click", triggerOpenLoginBrowser);
  document.getElementById("btn-login-shortcut").addEventListener("click", triggerOpenLoginBrowser);

  // Dropzone Image Upload Handling & AI Caption Trigger
  const dropzone = document.getElementById("image-dropzone");
  const fileInput = document.getElementById("campaign-image");
  const dzPlaceholder = document.getElementById("dz-preview-placeholder");
  const dzPreviewContainer = document.getElementById("dz-preview-container");
  const dzImgPreview = document.getElementById("dz-img-preview");
  const btnRemoveImg = document.getElementById("btn-remove-img");
  const btnReAnalyzeAI = document.getElementById("btn-re-analyze-ai");
  const aiGroup = document.getElementById("ai-suggestions-group");
  const aiMoodBadge = document.getElementById("ai-detected-mood-badge");
  const aiChipsContainer = document.getElementById("ai-chips-container");
  let selectedFile = null;

  async function analyzePhotoWithAI(file) {
    if (!file) return;

    aiGroup.style.display = "block";
    aiMoodBadge.textContent = "Analyzing Photo Style...";
    aiChipsContainer.innerHTML = `<div class="text-muted"><i class="fa-solid fa-spinner fa-spin"></i> AI Vision inspecting brightness, orientation & mood...</div>`;

    const formData = new FormData();
    formData.append("image", file);

    try {
      const res = await fetch("/api/ai/generate-captions", {
        method: "POST",
        body: formData
      });
      const data = await res.json();
      
      aiMoodBadge.textContent = data.detected_mood.replace('_', ' ').toUpperCase();
      aiChipsContainer.innerHTML = "";

      const suggestions = data.suggestions || [];
      suggestions.forEach((item, index) => {
        const chip = document.createElement("div");
        chip.className = "ai-chip" + (index === 0 ? " selected" : "");
        chip.innerHTML = `
          <div class="ai-chip-header">
            <span class="ai-chip-mood">${item.mood}</span>
            <span class="ai-chip-status">${index === 0 ? 'Selected ✅' : 'Click to Use'}</span>
          </div>
          <div class="ai-chip-text">${item.caption}</div>
        `;

        chip.addEventListener("click", () => {
          document.querySelectorAll(".ai-chip").forEach(c => {
            c.classList.remove("selected");
            const statusSpan = c.querySelector(".ai-chip-status");
            if (statusSpan) statusSpan.textContent = "Click to Use";
          });
          chip.classList.add("selected");
          const myStatus = chip.querySelector(".ai-chip-status");
          if (myStatus) myStatus.textContent = "Selected ✅";

          const txtArea = document.getElementById("campaign-text");
          const redditInput = document.getElementById("campaign-reddit-title");
          
          txtArea.value = item.caption;
          if (item.reddit_title) {
            redditInput.value = item.reddit_title;
          }

          // Smooth scroll to text area so user sees it filled!
          txtArea.scrollIntoView({ behavior: 'smooth', block: 'center' });
          txtArea.style.borderColor = "var(--primary)";
          setTimeout(() => { txtArea.style.borderColor = ""; }, 1200);
        });
        aiChipsContainer.appendChild(chip);

        // Auto-select the first suggestion by default
        if (index === 0) {
          document.getElementById("campaign-text").value = item.caption;
          if (item.reddit_title) {
            document.getElementById("campaign-reddit-title").value = item.reddit_title;
          }
        }
      });

    } catch (e) {
      aiChipsContainer.innerHTML = `<div style="color:#f43f5e;">Could not analyze photo.</div>`;
    }
  }

  dropzone.addEventListener("click", (e) => {
    if (e.target !== btnRemoveImg && !btnRemoveImg.contains(e.target) && e.target !== btnReAnalyzeAI && !btnReAnalyzeAI.contains(e.target)) {
      fileInput.click();
    }
  });

  fileInput.addEventListener("change", (e) => {
    if (fileInput.files && fileInput.files[0]) {
      selectedFile = fileInput.files[0];
      const reader = new FileReader();
      reader.onload = (re) => {
        dzImgPreview.src = re.target.result;
        dzPlaceholder.style.display = "none";
        dzPreviewContainer.style.display = "flex";
      };
      reader.readAsDataURL(selectedFile);
      analyzePhotoWithAI(selectedFile);
    }
  });

  btnRemoveImg.addEventListener("click", (e) => {
    e.stopPropagation();
    selectedFile = null;
    fileInput.value = "";
    dzPlaceholder.style.display = "block";
    dzPreviewContainer.style.display = "none";
    aiGroup.style.display = "none";
  });

  btnReAnalyzeAI.addEventListener("click", (e) => {
    e.stopPropagation();
    if (selectedFile) {
      analyzePhotoWithAI(selectedFile);
    }
  });

  // Drag & Drop
  ['dragenter', 'dragover'].forEach(eventName => {
    dropzone.addEventListener(eventName, (e) => {
      e.preventDefault();
      dropzone.style.borderColor = "var(--primary)";
    });
  });

  ['dragleave', 'drop'].forEach(eventName => {
    dropzone.addEventListener(eventName, (e) => {
      e.preventDefault();
      dropzone.style.borderColor = "rgba(255, 255, 255, 0.15)";
    });
  });

  dropzone.addEventListener("drop", (e) => {
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      selectedFile = e.dataTransfer.files[0];
      const reader = new FileReader();
      reader.onload = (re) => {
        dzImgPreview.src = re.target.result;
        dzPlaceholder.style.display = "none";
        dzPreviewContainer.style.display = "flex";
      };
      reader.readAsDataURL(selectedFile);
      analyzePhotoWithAI(selectedFile);
    }
  });

  // Submit Campaign Broadcast
  const formCampaign = document.getElementById("form-campaign");
  formCampaign.addEventListener("submit", async (e) => {
    e.preventDefault();

    const selectedPlatforms = Array.from(document.querySelectorAll('input[name="platform"]:checked')).map(cb => cb.value);
    if (selectedPlatforms.length === 0) {
      alert("Please select at least one platform (Twitter, Instagram, or Reddit).");
      return;
    }

    const text = document.getElementById("campaign-text").value.trim();
    const redditTitle = document.getElementById("campaign-reddit-title").value.trim();

    if (!text && !selectedFile) {
      alert("Please enter a caption or attach a photo.");
      return;
    }

    const formData = new FormData();
    formData.append("text", text);
    formData.append("platforms", JSON.stringify(selectedPlatforms));
    formData.append("reddit_title", redditTitle);
    if (selectedFile) {
      formData.append("image", selectedFile);
    }

    const btnSubmit = document.getElementById("btn-submit-campaign");
    btnSubmit.disabled = true;
    btnSubmit.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Launching Campaign...`;

    try {
      const res = await fetch("/api/campaign/publish", {
        method: "POST",
        body: formData
      });
      const data = await res.json();
      
      // Switch back to Dashboard to watch terminal
      document.querySelector('[data-tab="dashboard"]').click();
      alert("🚀 Campaign Launched! You can monitor the real-time execution in the Live Terminal below.");

    } catch (err) {
      alert(`Error launching campaign: ${err}`);
    } finally {
      btnSubmit.disabled = false;
      btnSubmit.innerHTML = `<i class="fa-solid fa-paper-plane"></i> Publish Campaign Everywhere`;
    }
  });

  // Auto-Liker Action Buttons
  document.getElementById("btn-run-twitter-liker").addEventListener("click", async () => {
    await fetch("/api/engager/like", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ platforms: ["twitter"] })
    });
    document.querySelector('[data-tab="dashboard"]').click();
  });

  document.getElementById("btn-run-ig-liker").addEventListener("click", async () => {
    await fetch("/api/engager/like", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ platforms: ["instagram"] })
    });
    document.querySelector('[data-tab="dashboard"]').click();
  });

  document.getElementById("btn-quick-like-all").addEventListener("click", async () => {
    await fetch("/api/engager/like", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ platforms: ["twitter", "instagram"] })
    });
  });

  document.getElementById("btn-goto-publisher").addEventListener("click", () => {
    document.querySelector('[data-tab="campaign"]').click();
  });

  document.getElementById("btn-quick-post-top").addEventListener("click", () => {
    document.querySelector('[data-tab="campaign"]').click();
  });

  // Settings Save
  document.getElementById("form-settings").addEventListener("submit", async (e) => {
    e.preventDefault();
    currentConfig.persona = {
      name: document.getElementById("setting-name").value,
      snapchat_username: document.getElementById("setting-snap").value,
      city: document.getElementById("setting-city").value,
      age: parseInt(document.getElementById("setting-age").value) || 21
    };
    currentConfig.delays = {
      min_action_delay: parseFloat(document.getElementById("setting-min-delay").value) || 3.0,
      max_action_delay: parseFloat(document.getElementById("setting-max-delay").value) || 7.0
    };

    await fetch("/api/config", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(currentConfig)
    });

    alert("Settings saved successfully!");
    loadConfig();
  });

  // Real-Time Stats & Live Terminal Polling
  const terminal = document.getElementById("live-terminal");
  let lastLogCount = 0;

  async function pollStatsAndLogs() {
    try {
      const res = await fetch("/api/status");
      const data = await res.json();

      // Update Stats
      document.getElementById("stat-posts").textContent = data.stats.posts_published || 0;
      document.getElementById("stat-likes").textContent = data.stats.likes_given || 0;
      document.getElementById("stat-follows").textContent = data.stats.follows_sent || 0;
      document.getElementById("stat-campaigns").textContent = data.stats.campaigns_run || 0;

      // Update System Status Dot
      const statusDot = document.getElementById("system-status-dot");
      const statusText = document.getElementById("system-status-text");
      if (data.is_running) {
        statusDot.style.backgroundColor = "#3b82f6";
        statusDot.style.boxShadow = "0 0 10px #3b82f6";
        statusText.textContent = data.current_task || "Working...";
      } else {
        statusDot.style.backgroundColor = "#10b981";
        statusDot.style.boxShadow = "0 0 10px #10b981";
        statusText.textContent = "System Ready";
      }

      // Update Logs
      const logs = data.logs || [];
      if (logs.length !== lastLogCount) {
        terminal.innerHTML = "";
        logs.forEach(line => {
          const p = document.createElement("div");
          p.className = "log-line";
          if (line.includes("❌") || line.includes("Error") || line.includes("failed")) {
            p.style.color = "#f43f5e";
          } else if (line.includes("✅") || line.includes("🎉") || line.includes("published")) {
            p.style.color = "#34d399";
          } else if (line.includes("❤️") || line.includes("Liked")) {
            p.style.color = "#ec4899";
          } else if (line.includes("⚠️")) {
            p.style.color = "#facc15";
          } else {
            p.style.color = "#e2e8f0";
          }
          p.textContent = line;
          terminal.appendChild(p);
        });
        terminal.scrollTop = terminal.scrollHeight;
        lastLogCount = logs.length;
      }

    } catch (e) {
      console.warn("Polling error:", e);
    }
  }

  // Clear Logs
  document.getElementById("btn-clear-logs").addEventListener("click", () => {
    terminal.innerHTML = `<div class="log-line text-muted">[System] Console cleared.</div>`;
    lastLogCount = 0;
  });

  document.getElementById("btn-refresh-stats").addEventListener("click", pollStatsAndLogs);

  // Initialize
  loadConfig();
  setInterval(pollStatsAndLogs, 1500);
});
