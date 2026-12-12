// ============================================
// 🌟 ЭПИЧНЫЕ ЭФФЕКТЫ ДЛЯ ДЕРЕВА
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    initParticles();
    initCounters();
    initSearch();
    initZoom();
    initParallax();
    initCardTilt();
});

// === ЛЕТАЮЩИЕ ЧАСТИЦЫ ===
function initParticles() {
    const canvas = document.getElementById('particles');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    
    let particles = [];
    const colors = ['#4facfe', '#ff6ec7', '#43e97b', '#ffd700'];
    
    function resize() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
    resize();
    window.addEventListener('resize', resize);
    
    class Particle {
        constructor() {
            this.reset();
        }
        reset() {
            this.x = Math.random() * canvas.width;
            this.y = Math.random() * canvas.height;
            this.size = Math.random() * 3 + 1;
            this.speedX = (Math.random() - 0.5) * 0.5;
            this.speedY = (Math.random() - 0.5) * 0.5;
            this.color = colors[Math.floor(Math.random() * colors.length)];
            this.opacity = Math.random() * 0.5 + 0.2;
            this.pulse = Math.random() * Math.PI * 2;
        }
        update() {
            this.x += this.speedX;
            this.y += this.speedY;
            this.pulse += 0.02;
            
            if (this.x < 0 || this.x > canvas.width || 
                this.y < 0 || this.y > canvas.height) {
                this.reset();
            }
        }
        draw() {
            const currentOpacity = this.opacity * (0.5 + Math.sin(this.pulse) * 0.5);
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
            ctx.fillStyle = this.color;
            ctx.globalAlpha = currentOpacity;
            ctx.shadowBlur = 15;
            ctx.shadowColor = this.color;
            ctx.fill();
            ctx.globalAlpha = 1;
            ctx.shadowBlur = 0;
        }
    }
    
    for (let i = 0; i < 60; i++) {
        particles.push(new Particle());
    }
    
    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        particles.forEach(p => {
            p.update();
            p.draw();
        });
        requestAnimationFrame(animate);
    }
    animate();
}

// === АНИМИРОВАННЫЕ СЧЁТЧИКИ ===
function initCounters() {
    const counters = document.querySelectorAll('.stat-num');
    counters.forEach(counter => {
        const target = parseInt(counter.dataset.target) || 0;
        const duration = 1500;
        const start = performance.now();
        
        function update(now) {
            const elapsed = now - start;
            const progress = Math.min(elapsed / duration, 1);
            const eased = 1 - Math.pow(1 - progress, 3);
            counter.textContent = Math.floor(eased * target);
            if (progress < 1) requestAnimationFrame(update);
            else counter.textContent = target;
        }
        requestAnimationFrame(update);
    });
}

// === ПОИСК С ПОДСВЕТКОЙ ===
function initSearch() {
    const input = document.getElementById('searchInput');
    if (!input) return;
    
    input.addEventListener('input', (e) => {
        const query = e.target.value.toLowerCase().trim();
        const nodes = document.querySelectorAll('.tree-node');
        
        if (!query) {
            nodes.forEach(n => {
                n.classList.remove('highlighted', 'dimmed');
            });
            return;
        }
        
        nodes.forEach(node => {
            const name = node.dataset.name || '';
            if (name.includes(query)) {
                node.classList.add('highlighted');
                node.classList.remove('dimmed');
            } else {
                node.classList.remove('highlighted');
                node.classList.add('dimmed');
            }
        });
    });
}

// === ЗУМ ДЕРЕВА ===
function initZoom() {
    const container = document.getElementById('treeContainer');
    const zoomIn = document.getElementById('zoomIn');
    const zoomOut = document.getElementById('zoomOut');
    const reset = document.getElementById('resetView');
    if (!container) return;
    
    let scale = 1;
    
    function applyZoom() {
        container.style.transform = `scale(${scale})`;
    }
    
    if (zoomIn) zoomIn.addEventListener('click', () => {
        scale = Math.min(scale + 0.15, 2);
        applyZoom();
    });
    if (zoomOut) zoomOut.addEventListener('click', () => {
        scale = Math.max(scale - 0.15, 0.4);
        applyZoom();
    });
    if (reset) reset.addEventListener('click', () => {
        scale = 1;
        applyZoom();
    });
    
    // Зум колёсиком мыши
    container.addEventListener('wheel', (e) => {
        e.preventDefault();
        if (e.deltaY < 0) scale = Math.min(scale + 0.1, 2);
        else scale = Math.max(scale - 0.1, 0.4);
        applyZoom();
    }, { passive: false });
}

// === ПАРАЛЛАКС ФОНА ===
function initParallax() {
    const orbs = document.querySelectorAll('.orb');
    if (!orbs.length) return;
    
    document.addEventListener('mousemove', (e) => {
        const x = (e.clientX / window.innerWidth - 0.5) * 2;
        const y = (e.clientY / window.innerHeight - 0.5) * 2;
        
        orbs.forEach((orb, i) => {
            const depth = (i + 1) * 15;
            orb.style.transform = `translate(${x * depth}px, ${y * depth}px)`;
        });
    });
}

// === 3D НАКЛОН КАРТОЧЕК ===
function initCardTilt() {
    const cards = document.querySelectorAll('.person-card');
    cards.forEach(card => {
        card.addEventListener('mousemove', (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            const rotateX = (y - centerY) / 10;
            const rotateY = (centerX - x) / 10;
            
            card.style.transform = `translateY(-8px) scale(1.05) perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
        });
        
        card.addEventListener('mouseleave', () => {
            card.style.transform = '';
        });
    });
}
