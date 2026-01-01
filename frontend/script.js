document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('bazi-form');
    const monthSelect = document.getElementById('month');
    const daySelect = document.getElementById('day');
    const unknownTimeCheckbox = document.getElementById('unknown-time');
    const timeInput = document.getElementById('time');
    const resultSection = document.getElementById('result-section');
    const inputSection = document.getElementById('input-section');
    const resetBtn = document.getElementById('reset-btn');

    let currentAnalysisData = null;
    let chartInstance = null;

    // Populate Months
    for (let i = 1; i <= 12; i++) {
        const opt = document.createElement('option');
        opt.value = i;
        opt.textContent = i;
        monthSelect.appendChild(opt);
    }

    // Populate Days (Simple 1-31, validation can be added later)
    for (let i = 1; i <= 31; i++) {
        const opt = document.createElement('option');
        opt.value = i;
        opt.textContent = i;
        daySelect.appendChild(opt);
    }

    // Handle Unknown Time Toggle
    unknownTimeCheckbox.addEventListener('change', (e) => {
        if (e.target.checked) {
            timeInput.disabled = true;
            timeInput.value = '';
        } else {
            timeInput.disabled = false;
        }
    });

    // Handle Form Submit
    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        const formData = new FormData(form);
        const gender = formData.get('gender');
        const year = parseInt(document.getElementById('year').value);
        const month = parseInt(document.getElementById('month').value);
        const day = parseInt(document.getElementById('day').value);
        const timeKnown = !unknownTimeCheckbox.checked;

        let hour = 0;
        let minute = 0;

        if (timeKnown && timeInput.value) {
            const [h, m] = timeInput.value.split(':').map(Number);
            hour = h;
            minute = m;
        }

        const payload = {
            gender,
            year,
            month,
            day,
            time_known: timeKnown,
            hour,
            minute
        };

        try {
            const response = await fetch('/api/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });

            if (!response.ok) throw new Error('API Error');

            const data = await response.json();
            renderResults(data);

            inputSection.classList.add('hidden');
            resultSection.classList.remove('hidden');

        } catch (error) {
            console.error(error);
            alert('Error calculating BaZi. Please try again.');
        }
    });

    resetBtn.addEventListener('click', () => {
        resultSection.classList.add('hidden');
        inputSection.classList.remove('hidden');
    });

    // Language Tabs
    const tabBtns = document.querySelectorAll('.tab-btn');
    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            tabBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            const lang = btn.dataset.lang;
            updateAnalysisLanguage(lang);
        });
    });

    function renderResults(data) {
        const bazi = data.bazi;
        currentAnalysisData = data.profiling.analysis;

        // --- 1. Basic Info Section ---
        const basicDiv = document.getElementById('basic-info-display');
        basicDiv.innerHTML = `
            <div class="info-row">
                <span class="info-label">Date of Birth (出生日期):</span>
                <span class="info-value">${bazi.solar_date}</span>
            </div>
            <div class="info-row">
                <span class="info-label">Gender (性别):</span>
                <span class="info-value">${bazi.gender}</span>
            </div>
            <div class="info-row">
                <span class="info-label">Zodiac (生肖):</span>
                <span class="info-value">${bazi.zodiac}</span>
            </div>
            <div class="info-row">
                <span class="info-label">Day Master (日主):</span>
                <span class="info-value">${bazi.day_master}</span>
            </div>
            <div class="info-row">
                <span class="info-label">Life Star - Gua (命卦):</span>
                <span class="info-value">${bazi.life_star}</span>
            </div>
            <div class="highlight-row info-row">
                <span class="info-label" style="color: #b45309;">Main Structure (命格):</span>
                <span class="info-value" style="color: #b45309;">${bazi.main_structure}</span>
            </div>
            
            <div class="special-stars-section">
                <h4>Special Stars (神煞)</h4>
                <div class="stars-grid">
                    <div class="info-row"><span class="info-label">Nobleman (天乙贵人):</span> <span class="info-value">${bazi.special_stars.nobleman}</span></div>
                    <div class="info-row"><span class="info-label">Sky Horse (驿马星):</span> <span class="info-value">${bazi.special_stars.sky_horse}</span></div>
                    <div class="info-row"><span class="info-label">Peach Blossom (桃花星):</span> <span class="info-value">${bazi.special_stars.peach_blossom}</span></div>
                    <div class="info-row"><span class="info-label">Intelligence (文昌星):</span> <span class="info-value">${bazi.special_stars.intelligence}</span></div>
                    <div class="info-row"><span class="info-label">Solitary (孤辰星):</span> <span class="info-value">${bazi.special_stars.solitary}</span></div>
                    <div class="info-row"><span class="info-label">Lonesome (寡宿星):</span> <span class="info-value">${bazi.special_stars.lonesome}</span></div>
                </div>
            </div>
        `;

        // --- 2. Four Pillars Table ---
        const pillarsTableBody = document.querySelector('#pillars-table tbody');
        const pillars = bazi.pillars_with_elements;
        const hiddenStems = bazi.hidden_stems_with_elements;

        // Helper function to get element color class
        const getElementClass = (element) => {
            return `char-${element.toLowerCase()}`;
        };

        // Helper to format character with color
        const formatChar = (char, element, isBig = false) => {
            if (!char) return '';  // Return empty if no character
            const colorClass = getElementClass(element);
            const sizeClass = isBig ? 'big-char' : '';
            return `<span class="${colorClass} ${sizeClass}">${char}</span>`;
        };

        // Helper to format character with bilingual text
        const formatBilingual = (char, en, element, isBig = false) => {
            if (!char) return '';
            const colorClass = getElementClass(element);
            const sizeClass = isBig ? 'big-char' : '';
            return `
                <div class="bilingual-cell">
                    <span class="${colorClass} ${sizeClass}">${char}</span>
                    <span class="bilingual-text">${en || ''}</span>
                </div>
            `;
        };

        // Helper to render hour pillar (may be empty if time unknown)
        const renderHourStem = () => {
            if (!pillars.hour.stem) {
                return '<span style="color: var(--text-muted); font-size: 0.9rem;">Unknown<br>未知</span>';
            }
            return `
                ${formatBilingual(pillars.hour.stem, pillars.hour.stem_en, pillars.hour.stem_element, true)}
                <span class="ten-god-label">${pillars.hour.stem_ten_god}</span>
            `;
        };

        const renderHourBranch = () => {
            if (!pillars.hour.branch) {
                return '<span style="color: var(--text-muted); font-size: 0.9rem;">Unknown<br>未知</span>';
            }
            return formatBilingual(pillars.hour.branch, pillars.hour.branch_en, pillars.hour.branch_element, true);
        };

        const renderHourHidden = () => {
            if (!hiddenStems.hour || hiddenStems.hour.length === 0) {
                return '<span style="color: var(--text-muted); font-size: 0.8rem;">-</span>';
            }
            return hiddenStems.hour.map(h =>
                `${formatBilingual(h.stem, h.stem_en, h.element)}<span class="ten-god-label">${h.ten_god}</span>`
            ).join('<br>');
        };

        pillarsTableBody.innerHTML = `
            <tr>
                <td class="info-label">Stem<br>天干</td>
                <td>${renderHourStem()}</td>
                <td>
                    ${formatBilingual(pillars.day.stem, pillars.day.stem_en, pillars.day.stem_element, true)}
                    <span class="ten-god-label">${pillars.day.stem_ten_god}</span>
                </td>
                <td>
                    ${formatBilingual(pillars.month.stem, pillars.month.stem_en, pillars.month.stem_element, true)}
                    <span class="ten-god-label">${pillars.month.stem_ten_god}</span>
                </td>
                <td>
                    ${formatBilingual(pillars.year.stem, pillars.year.stem_en, pillars.year.stem_element, true)}
                    <span class="ten-god-label">${pillars.year.stem_ten_god}</span>
                </td>
            </tr>
            <tr>
                <td class="info-label">Branch<br>地支</td>
                <td>${renderHourBranch()}</td>
                <td>${formatBilingual(pillars.day.branch, pillars.day.branch_en, pillars.day.branch_element, true)}</td>
                <td>${formatBilingual(pillars.month.branch, pillars.month.branch_en, pillars.month.branch_element, true)}</td>
                <td>${formatBilingual(pillars.year.branch, pillars.year.branch_en, pillars.year.branch_element, true)}</td>
            </tr>
            <tr>
                <td class="info-label">Hidden Stems<br>藏干</td>
                <td class="hidden-stems-row">${renderHourHidden()}</td>
                <td class="hidden-stems-row">
                    ${hiddenStems.day.map(h =>
            `${formatBilingual(h.stem, h.stem_en, h.element)}<span class="ten-god-label">${h.ten_god}</span>`
        ).join('<br>')}
                </td>
                <td class="hidden-stems-row">
                    ${hiddenStems.month.map(h =>
            `${formatBilingual(h.stem, h.stem_en, h.element)}<span class="ten-god-label">${h.ten_god}</span>`
        ).join('<br>')}
                </td>
                <td class="hidden-stems-row">
                    ${hiddenStems.year.map(h =>
            `${formatBilingual(h.stem, h.stem_en, h.element)}<span class="ten-god-label">${h.ten_god}</span>`
        ).join('<br>')}
                </td>
            </tr>
        `;

        // --- 2.5. Ten Profiles Section (Bar Chart) ---
        const tenProfilesDiv = document.getElementById('ten-profiles-display');
        tenProfilesDiv.innerHTML = '';

        if (bazi.ten_profiles_scores && bazi.ten_profiles_scores.length > 0) {
            // Find max score for scaling
            const maxScore = Math.max(...bazi.ten_profiles_scores.map(p => p.score), 1);

            bazi.ten_profiles_scores.forEach((profile, index) => {
                const barWidth = (profile.score / maxScore) * 100;
                const barColor = `hsl(${(index * 36) % 360}, 70%, 60%)`; // Different color for each

                const row = document.createElement('div');
                row.className = 'profile-bar-row';
                row.innerHTML = `
                    <div class="profile-name-col">${profile.full_name}</div>
                    <div class="profile-bar-col">
                        <div class="profile-bar-bg">
                            <div class="profile-bar-fill" style="width: ${barWidth}%; background-color: ${barColor};">
                                <span class="profile-bar-value">${profile.score}</span>
                            </div>
                        </div>
                    </div>
                    <div class="profile-desc-col">${profile.description}</div>
                `;
                tenProfilesDiv.appendChild(row);
            });
        } else {
            tenProfilesDiv.innerHTML = '<p style="color: var(--text-muted);">No Ten Profiles data available.</p>';
        }

        // --- 3. Five Elements Table ---
        const elementsTableBody = document.getElementById('elements-table-body');
        elementsTableBody.innerHTML = '';

        bazi.five_elements_details.forEach(detail => {
            const row = document.createElement('tr');
            // Add color class
            const colorClass = `element-${detail.element.toLowerCase()}`;

            row.innerHTML = `
                <td class="${colorClass}" style="font-weight:bold;">${detail.element}</td>
                <td>${detail.score}</td>
                <td>${detail.percentage}</td>
                <td style="text-align: left; font-size: 0.9em;">${detail.factor}</td>
            `;
            elementsTableBody.appendChild(row);
        });

        // Render Luck Pillars (Two Rows)
        const luckDiv = document.getElementById('luck-display');
        luckDiv.innerHTML = '';

        // Split into two rows (6 per row for 12 decades)
        const halfLength = Math.ceil(bazi.luck_pillars.length / 2);
        const firstRow = bazi.luck_pillars.slice(0, halfLength);
        const secondRow = bazi.luck_pillars.slice(halfLength);

        // Helper to create a luck pillar card
        const createLuckCard = (lp) => {
            const div = document.createElement('div');
            div.className = 'luck-card';

            // Color the gan and zhi characters based on their elements
            // Use formatBilingual here for consistency
            const ganColored = formatBilingual(lp.gan, lp.gan_en, lp.gan_element);
            const zhiColored = formatBilingual(lp.zhi, lp.zhi_en, lp.zhi_element);

            div.innerHTML = `
                <div class="luck-age">${lp.start_age} - ${lp.end_age}</div>
                <div class="luck-ganzhi">${ganColored}${zhiColored}</div>
                <div class="luck-element">${lp.dominant_element}</div>
                <div class="luck-year">${lp.start_year}</div>
            `;
            return div;
        };

        // Create first row container
        const firstRowDiv = document.createElement('div');
        firstRowDiv.className = 'luck-row';
        firstRow.forEach(lp => firstRowDiv.appendChild(createLuckCard(lp)));
        luckDiv.appendChild(firstRowDiv);

        // Create second row container
        if (secondRow.length > 0) {
            const secondRowDiv = document.createElement('div');
            secondRowDiv.className = 'luck-row';
            secondRow.forEach(lp => secondRowDiv.appendChild(createLuckCard(lp)));
            luckDiv.appendChild(secondRowDiv);
        }

        // Render Chart
        renderChart(bazi.five_elements);

        // Render Analysis (Default English)
        updateAnalysisLanguage('en');
    }

    function renderChart(elements) {
        const ctx = document.getElementById('elementsChart').getContext('2d');

        if (chartInstance) {
            chartInstance.destroy();
        }

        const dataValues = [
            elements.Wood || 0,
            elements.Fire || 0,
            elements.Earth || 0,
            elements.Metal || 0,
            elements.Water || 0
        ];

        chartInstance = new Chart(ctx, {
            type: 'radar',
            data: {
                labels: ['Wood 木', 'Fire 火', 'Earth 土', 'Metal 金', 'Water 水'],
                datasets: [{
                    label: 'Five Elements Strength',
                    data: dataValues,
                    backgroundColor: 'rgba(99, 102, 241, 0.2)',
                    borderColor: '#6366f1',
                    pointBackgroundColor: '#ec4899',
                    pointBorderColor: '#fff',
                    pointHoverBackgroundColor: '#fff',
                    pointHoverBorderColor: '#ec4899'
                }]
            },
            options: {
                scales: {
                    r: {
                        angleLines: {
                            color: 'rgba(255, 255, 255, 0.1)'
                        },
                        grid: {
                            color: 'rgba(255, 255, 255, 0.1)'
                        },
                        pointLabels: {
                            color: '#94a3b8',
                            font: {
                                size: 12
                            }
                        },
                        ticks: {
                            display: false,
                            backdropColor: 'transparent'
                        }
                    }
                },
                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });
    }

    function updateAnalysisLanguage(lang) {
        const contentDiv = document.getElementById('analysis-content');
        if (currentAnalysisData && currentAnalysisData[lang]) {
            // Convert markdown-like text to HTML (simple replacement)
            let html = currentAnalysisData[lang];
            html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
            html = html.replace(/\n/g, '<br>');
            contentDiv.innerHTML = html;
        }
    }
});
