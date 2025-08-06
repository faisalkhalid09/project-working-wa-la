/**
 * Rantilini Portfolio Website - Interactive JavaScript
 * Handles filtering, NDA authentication, and dynamic content loading
 */

class PortfolioApp {
    constructor() {
        this.currentFilters = {
            disciplines: new Set(),
            industries: new Set()
        };
        this.ndaAuthenticated = false;
        this.sessionToken = null;
        this.portfolioEntries = [];
        this.lockAnimationSVG = null;
        
        this.init();
    }

    async init() {
        this.setupEventListeners();
        this.loadLockAnimationSVG();
        await this.loadPortfolioEntries();
        this.setupFilterHandlers();
        this.setupNDAForm();
        this.createPortfolioSection();
    }

    setupEventListeners() {
        // Theme toggle
        const themeToggle = document.getElementById('theme-toggle');
        if (themeToggle) {
            themeToggle.addEventListener('change', this.handleThemeToggle.bind(this));
        }

        // Header click to show NDA form
        const toggleInput = document.getElementById('toggle-input');
        const header = document.querySelector('h1');
        if (header && toggleInput) {
            header.addEventListener('click', () => {
                toggleInput.checked = !toggleInput.checked;
                this.animateLockIcons();
            });
        }
    }

    loadLockAnimationSVG() {
        // Load the provided SVG animation for lock/unlock
        fetch('./aToPadlockVectorFrames.svg')
            .then(response => response.text())
            .then(svgText => {
                this.lockAnimationSVG = svgText;
            })
            .catch(error => {
                console.warn('Could not load lock animation SVG:', error);
            });
    }

    async loadPortfolioEntries() {
        try {
            console.log('Loading portfolio entries from: ./data/portfolio_entries.json');
            const response = await fetch('./data/portfolio_entries.json');
            
            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }
            
            const data = await response.json();
            this.portfolioEntries = data || [];
            console.log(`Loaded ${this.portfolioEntries.length} portfolio entries`);
            
        } catch (error) {
            console.error('Failed to load portfolio entries:', error);
            this.portfolioEntries = [];
            this.showNotification('Failed to load portfolio data. Please refresh the page.', 'error');
        }
    }

    setupFilterHandlers() {
        // Discipline filters
        const disciplineInputs = document.querySelectorAll('.discipline-toggle');
        disciplineInputs.forEach(input => {
            input.addEventListener('change', (e) => {
                const discipline = this.getDisciplineFromId(e.target.id);
                if (e.target.checked) {
                    this.currentFilters.disciplines.add(discipline);
                } else {
                    this.currentFilters.disciplines.delete(discipline);
                }
                this.updatePortfolioDisplay();
            });
        });

        // Industry filters
        const industryInputs = document.querySelectorAll('.industry-toggle');
        industryInputs.forEach(input => {
            input.addEventListener('change', (e) => {
                const industry = this.getIndustryFromId(e.target.id);
                if (e.target.checked) {
                    this.currentFilters.industries.add(industry);
                } else {
                    this.currentFilters.industries.delete(industry);
                }
                this.updatePortfolioDisplay();
            });
        });
    }

    setupNDAForm() {
        const ndaForm = document.getElementById('secure-input');
        const submitButton = document.querySelector('#fold-down .icon-button');
        
        if (ndaForm && submitButton) {
            submitButton.addEventListener('click', () => this.submitNDACode(ndaForm.value));
            ndaForm.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    this.submitNDACode(ndaForm.value);
                }
            });
        }
    }

    submitNDACode(code) {
        if (!code || code.trim().length === 0) {
            this.showNotification('Please enter an NDA code', 'error');
            return;
        }

        // Simple client-side NDA validation for static deployment
        // In a real deployment, this would be handled by a secure backend
        const validCodes = ['RANTILINI2024', 'PORTFOLIO_ACCESS', 'DEMO_CODE'];
        
        if (validCodes.includes(code.trim().toUpperCase())) {
            this.ndaAuthenticated = true;
            this.showNotification('NDA code validated successfully!', 'success');
            this.animateUnlock();
            this.updatePortfolioDisplay();
        } else {
            this.showNotification('Invalid NDA code', 'error');
        }
    }

    updatePortfolioDisplay() {
        // Filter entries locally
        let filteredEntries = this.portfolioEntries;
        
        // Filter by disciplines
        if (this.currentFilters.disciplines.size > 0) {
            filteredEntries = filteredEntries.filter(entry => 
                entry.disciplines.some(discipline => 
                    this.currentFilters.disciplines.has(discipline)
                )
            );
        }
        
        // Filter by industries
        if (this.currentFilters.industries.size > 0) {
            filteredEntries = filteredEntries.filter(entry => 
                entry.industries.some(industry => 
                    this.currentFilters.industries.has(industry)
                )
            );
        }

        // Filter by NDA requirement (hide NDA-required entries if not authenticated)
        // Note: For static deployment, we'll still show NDA entries but mark them as gated
        
        this.renderPortfolioCards(filteredEntries);
    }

    createPortfolioSection() {
        // Check if portfolio section already exists
        if (document.getElementById('portfolio-section')) {
            return;
        }

        // Create portfolio section after the contact section
        const contactSection = document.getElementById('contact');
        if (!contactSection) return;

        const portfolioSection = document.createElement('section');
        portfolioSection.id = 'portfolio-section';
        portfolioSection.className = 'section';
        portfolioSection.innerHTML = `
            <h2>Portfolio</h2>
            <div class="filter-info" id="filter-info">
                <span class="filter-count"></span>
                <button class="clear-filters" onclick="portfolioApp.clearAllFilters()">Clear All Filters</button>
            </div>
            <div id="portfolio-grid" class="portfolio-grid">
                <!-- Portfolio cards will be dynamically inserted here -->
            </div>
        `;

        contactSection.insertAdjacentElement('afterend', portfolioSection);
        
        // Initial load of all entries
        this.updatePortfolioDisplay();
    }

    renderPortfolioCards(entries) {
        const grid = document.getElementById('portfolio-grid');
        const filterInfo = document.getElementById('filter-info');
        
        if (!grid) return;

        // Update filter info
        const activeFilters = [...this.currentFilters.disciplines, ...this.currentFilters.industries];
        const countText = entries.length === 1 ? '1 project' : `${entries.length} projects`;
        const filterText = activeFilters.length > 0 ? ` matching "${activeFilters.join(', ')}"` : '';
        
        if (filterInfo) {
            filterInfo.querySelector('.filter-count').textContent = countText + filterText;
            filterInfo.style.display = entries.length > 0 || activeFilters.length > 0 ? 'flex' : 'none';
        }

        // Clear existing cards
        grid.innerHTML = '';

        if (entries.length === 0) {
            if (activeFilters.length > 0) {
                grid.innerHTML = '<div class="no-results">No projects match your current filters. Try adjusting your selection.</div>';
            } else {
                grid.innerHTML = '<div class="loading">Loading portfolio entries...</div>';
            }
            return;
        }

        // Render cards
        entries.forEach(entry => {
            const card = this.createPortfolioCard(entry);
            grid.appendChild(card);
        });
    }

    createPortfolioCard(entry) {
        const card = document.createElement('div');
        card.className = `portfolio-card ${entry.nda_required && !this.ndaAuthenticated ? 'nda-gated' : ''}`;
        card.dataset.entryId = entry.id;

        const thumbnail = entry.thumbnail || '/static/images/placeholder-thumb.jpg';
        const affiliateLogos = entry.affiliate_institutions.map(inst => 
            `<span class="affiliate-logo" title="${inst}">${inst.substring(0, 3).toUpperCase()}</span>`
        ).join('');

        const disciplineTags = entry.disciplines.map(d => `<span class="tag discipline-tag">${d}</span>`).join('');
        const industryTags = entry.industries.map(i => `<span class="tag industry-tag">${i}</span>`).join('');

        card.innerHTML = `
            <div class="card-thumbnail">
                <img src="${thumbnail}" alt="${entry.title}" loading="lazy" />
                ${entry.nda_required && !this.ndaAuthenticated ? '<div class="nda-overlay">NDA REQUIRED</div>' : ''}
            </div>
            <div class="card-content">
                <h3 class="card-title">${entry.title}</h3>
                <p class="card-brief">${entry.brief}</p>
                <div class="card-meta">
                    <span class="card-date">${this.formatDateRange(entry.date_start, entry.date_end)}</span>
                    <div class="card-affiliates">${affiliateLogos}</div>
                </div>
                <div class="card-tags">
                    ${disciplineTags}
                    ${industryTags}
                </div>
                ${entry.links ? this.createLinksSection(entry.links) : ''}
            </div>
            ${entry.nda_required && !this.ndaAuthenticated ? '<div class="blur-overlay"></div>' : ''}
        `;

        // Add click handler
        card.addEventListener('click', () => {
            if (entry.nda_required && !this.ndaAuthenticated) {
                this.showNDAPrompt();
            } else {
                this.showEntryDetail(entry);
            }
        });

        return card;
    }

    createLinksSection(links) {
        const linkElements = Object.entries(links).map(([type, url]) => {
            const icon = this.getLinkIcon(type);
            return `<a href="${url}" target="_blank" class="card-link" onclick="event.stopPropagation()">${icon} ${type}</a>`;
        }).join('');
        
        return `<div class="card-links">${linkElements}</div>`;
    }

    getLinkIcon(type) {
        const icons = {
            demo: '🚀',
            github: '💻',
            publications: '📄',
            website: '🌐'
        };
        return icons[type] || '🔗';
    }

    formatDateRange(start, end) {
        const startDate = new Date(start + '-01');
        const startStr = startDate.toLocaleDateString('en-US', { year: 'numeric', month: 'short' });
        
        if (!end) {
            return `${startStr} - Present`;
        }
        
        const endDate = new Date(end + '-01');
        const endStr = endDate.toLocaleDateString('en-US', { year: 'numeric', month: 'short' });
        return `${startStr} - ${endStr}`;
    }

    showEntryDetail(entry) {
        // Create modal for entry details
        const modal = document.createElement('div');
        modal.className = 'entry-modal';
        modal.innerHTML = `
            <div class="modal-content">
                <button class="modal-close">&times;</button>
                <h2>${entry.title}</h2>
                <div class="modal-body">
                    <img src="${entry.thumbnail}" alt="${entry.title}" class="modal-image" />
                    <p class="modal-brief">${entry.brief}</p>
                    <div class="modal-meta">
                        <strong>Project Division:</strong> ${entry.project_division || 'N/A'}<br>
                        <strong>Duration:</strong> ${this.formatDateRange(entry.date_start, entry.date_end)}<br>
                        <strong>Institutions:</strong> ${entry.affiliate_institutions.join(', ')}<br>
                        <strong>Skills:</strong> ${entry.skills ? entry.skills.join(', ') : 'N/A'}
                    </div>
                    ${entry.links ? this.createLinksSection(entry.links) : ''}
                </div>
            </div>
        `;

        document.body.appendChild(modal);
        
        // Close handlers
        modal.querySelector('.modal-close').addEventListener('click', () => {
            document.body.removeChild(modal);
        });
        
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                document.body.removeChild(modal);
            }
        });
    }

    showNDAPrompt() {
        const toggleInput = document.getElementById('toggle-input');
        if (toggleInput) {
            toggleInput.checked = true;
            this.animateLockIcons();
            document.getElementById('secure-input')?.focus();
        }
    }

    animateLockIcons() {
        // Animate the 'a' letters in the name to show lock/unlock animation
        const nameElements = document.querySelectorAll('h1 span');
        nameElements.forEach(nameSpan => {
            const text = nameSpan.textContent;
            if (text && text.includes('a')) {
                // Add subtle animation to indicate interactivity
                nameSpan.style.transform = 'translateY(-2px)';
                setTimeout(() => {
                    nameSpan.style.transform = '';
                }, 300);
            }
        });
    }

    animateUnlock() {
        // Visual feedback for successful NDA unlock
        const iconButton = document.querySelector('#fold-down .icon-button i');
        if (iconButton) {
            iconButton.className = 'fas fa-unlock';
            iconButton.style.color = '#4CAF50';
            
            setTimeout(() => {
                const toggleInput = document.getElementById('toggle-input');
                if (toggleInput) {
                    toggleInput.checked = false;
                }
            }, 1500);
        }
    }

    showNotification(message, type = 'info') {
        // Remove existing notifications
        const existing = document.querySelectorAll('.notification');
        existing.forEach(n => n.remove());

        const notification = document.createElement('div');
        notification.className = `notification ${type}`;
        notification.textContent = message;
        
        document.body.appendChild(notification);
        
        // Auto-remove after 4 seconds
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 4000);
    }

    clearAllFilters() {
        // Clear discipline filters
        this.currentFilters.disciplines.clear();
        const disciplineInputs = document.querySelectorAll('.discipline-toggle');
        disciplineInputs.forEach(input => input.checked = false);

        // Clear industry filters
        this.currentFilters.industries.clear();
        const industryInputs = document.querySelectorAll('.industry-toggle');
        industryInputs.forEach(input => input.checked = false);

        // Update display
        this.updatePortfolioDisplay();
    }

    getDisciplineFromId(id) {
        const mapping = {
            'disc-rob': 'Robotics',
            'disc-ai': 'AI/ML & Computer Vision',
            'disc-elec': 'Electronics'
        };
        return mapping[id] || id;
    }

    getIndustryFromId(id) {
        const mapping = {
            'ind-health': 'Healthcare',
            'ind-surg': 'Surgery',
            'ind-metro': 'Metrology',
            'ind-agri': 'Agriculture',
            'ind-xr': 'AR/VR'
        };
        return mapping[id] || id;
    }

    handleThemeToggle() {
        // Theme toggle is handled by CSS, but we can add any JS-specific theme changes here
        console.log('Theme toggled');
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.portfolioApp = new PortfolioApp();
});

// Smooth scrolling for anchor links
document.addEventListener('click', (e) => {
    if (e.target.matches('a[href^="#"]')) {
        e.preventDefault();
        const targetId = e.target.getAttribute('href').substring(1);
        const targetElement = document.getElementById(targetId);
        if (targetElement) {
            targetElement.scrollIntoView({ behavior: 'smooth' });
        }
    }
});
