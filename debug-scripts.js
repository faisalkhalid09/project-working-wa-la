// Debug version to identify the issue
console.log('Debug script loaded');

document.addEventListener('DOMContentLoaded', () => {
    console.log('DOM loaded');
    
    // Check if contact section exists
    const contactSection = document.getElementById('contact');
    console.log('Contact section found:', contactSection);
    
    if (contactSection) {
        console.log('Adding portfolio section...');
        
        const portfolioSection = document.createElement('section');
        portfolioSection.id = 'portfolio-section';
        portfolioSection.className = 'section';
        portfolioSection.innerHTML = `
            <h2>Portfolio</h2>
            <div id="portfolio-grid" class="portfolio-grid">
                <div>Debug: Portfolio section created successfully!</div>
            </div>
        `;
        
        contactSection.insertAdjacentElement('afterend', portfolioSection);
        console.log('Portfolio section added');
    } else {
        console.error('Contact section not found!');
    }
});
