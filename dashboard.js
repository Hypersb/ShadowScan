// ShadowScan Dashboard - Frontend Logic
const API = 'http://localhost:5000/api';

// PAGE NAVIGATION
function showPage(name) {
    document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    document.getElementById(name).classList.add('active');
    event.target.classList.add('active');

    if (name === 'history') loadHistory();
    if (name === 'insights') loadInsights();
    if (name === 'dashboard') loadStats();
}

// FILE UPLOAD
const uploadBox = document.getElementById('uploadBox');
const fileInput = document.getElementById('fileInput');

uploadBox.addEventListener('click', () => fileInput.click());

function handleDragOver(e) {
    e.preventDefault();
    uploadBox.classList.add('dragging');
}

function handleDragLeave() {
    uploadBox.classList.remove('dragging');
}

function handleDrop(e) {
    e.preventDefault();
    uploadBox.classList.remove('dragging');
    fileInput.files = e.dataTransfer.files;
    handleFileSelect();
}

function handleFileSelect(e) {
    const file = e?.target?.files?.[0] || fileInput.files[0];
    if (!file) return;

    if (!file.name.match(/\.(log|txt)$/)) {
        showError('Please upload a .log or .txt file');
        return;
    }

    uploadFile(file);
}

async function uploadFile(file) {
    const formData = new FormData();
    formData.append('file', file);

    try {
        showLoading(true);
        showError(null);

        const res = await fetch(`${API}/analyze`, {
            method: 'POST',
            body: formData
        });

        const data = await res.json();
        if (res.ok) {
            displayResults(data);
            setTimeout(loadStats, 500);
            setTimeout(loadHistory, 500);
        } else {
            showError(data.error);
        }
    } catch (err) {
        showError(err.message);
    } finally {
        showLoading(false);
    }
}

async function runSample(type) {
    try {
        showLoading(true);
        showError(null);

        const res = await fetch(`${API}/sample-analysis/${type}`);
        const data = await res.json();

        if (res.ok) {
            displayResults(data);
            setTimeout(loadStats, 500);
        } else {
            showError(data.error);
        }
    } catch (err) {
        showError(err.message);
    } finally {
        showLoading(false);
    }
}

// DISPLAY RESULTS
function displayResults(data) {
    const severity = data.severity.toLowerCase();
    const icon = { critical: '🔴', high: '🟠', medium: '🟡', low: '🟢' }[severity] || '⚪';

    let html = `
        <div class="results-card">
            <div class="results-header">
                <h2>Analysis Results</h2>
                <div class="severity ${severity}">${icon} ${data.severity}</div>
            </div>

            <div class="metrics">
                <div class="metric">
                    <label>Risk Score</label>
                    <div class="risk-bar">
                        <div class="risk-fill" style="width: ${data.risk_score}%"></div>
                    </div>
                    <div class="metric-val">${data.risk_score.toFixed(1)}/100</div>
                </div>
                <div class="metric">
                    <label>Entries</label>
                    <div class="metric-val">${data.entries_parsed}</div>
                </div>
                <div class="metric">
                    <label>Threats</label>
                    <div class="metric-val" style="color: var(--accent);">${data.threats_found}</div>
                </div>
                <div class="metric">
                    <label>Type</label>
                    <div class="metric-val">${data.log_type}</div>
                </div>
            </div>
    `;

    // AI INSIGHTS FOR THIS ANALYSIS
    if (data.risk_score > 0) {
        html += `
            <div class="ai-insights">
                <h4>🧠 AI Analysis</h4>
                ${generateInsights(data)}
            </div>
        `;
    }

    // THREATS DETECTED
    if (data.results) {
        html += '<div class="threats"><h3>Detected Threats</h3>';

        if (Object.keys(data.results.failed_logins).length > 0) {
            html += `
                <div class="threat danger">
                    <h4>🔴 Failed Login Attempts</h4>
                    <div class="threat-items">
                        ${Object.entries(data.results.failed_logins).map(([user, count]) => 
                            `<div class="threat-item"><span>${user}</span><span class="badge">${count}</span></div>`
                        ).join('')}
                    </div>
                </div>
            `;
        }

        if (Object.keys(data.results.http_404_errors).length > 0) {
            html += `
                <div class="threat warning">
                    <h4>⚠️ HTTP 404 Errors</h4>
                    <div class="threat-items">
                        ${Object.entries(data.results.http_404_errors).map(([ip, count]) => 
                            `<div class="threat-item"><span>${ip}</span><span class="badge">${count}</span></div>`
                        ).join('')}
                    </div>
                </div>
            `;
        }

        if (Object.keys(data.results.suspicious_user_agents).length > 0) {
            html += `
                <div class="threat warning">
                    <h4>🤖 Suspicious Agents</h4>
                    <div class="threat-items">
                        ${Object.entries(data.results.suspicious_user_agents).map(([agent, count]) => 
                            `<div class="threat-item"><span style="font-size:0.8em;font-family:monospace;">${agent}</span><span class="badge">${count}</span></div>`
                        ).join('')}
                    </div>
                </div>
            `;
        }

        if (Object.keys(data.results.high_frequency_ips).length > 0) {
            html += `
                <div class="threat critical">
                    <h4>🚨 High Frequency IPs</h4>
                    <div class="threat-items">
                        ${Object.entries(data.results.high_frequency_ips).map(([ip, count]) => 
                            `<div class="threat-item"><span>${ip}</span><span class="badge">${count} req</span></div>`
                        ).join('')}
                    </div>
                </div>
            `;
        }

        html += '</div>';
    }

    html += '</div>';
    document.getElementById('results').innerHTML = html;
}

// GENERATE AI INSIGHTS
function generateInsights(data) {
    const insights = [];
    const score = data.risk_score;
    const results = data.results;

    // Risk level assessment
    if (score >= 75) {
        insights.push('🔴 <strong>CRITICAL THREAT</strong>: Immediate action required. Multiple severe indicators detected.');
    } else if (score >= 50) {
        insights.push('🟠 <strong>HIGH RISK</strong>: Significant security concerns. Review and enhance protection measures.');
    } else if (score >= 25) {
        insights.push('🟡 <strong>MEDIUM RISK</strong>: Some concerns detected. Monitor closely and strengthen security posture.');
    } else {
        insights.push('🟢 <strong>LOW RISK</strong>: System appears relatively secure.');
    }

    // Specific threat recommendations
    const failedLogins = Object.values(results.failed_logins).reduce((a, b) => a + b, 0);
    if (failedLogins > 20) {
        insights.push('⚠️ Brute force attack detected with ' + failedLogins + ' failed attempts. Consider implementing rate limiting.');
    } else if (failedLogins > 10) {
        insights.push('⚠️ Multiple failed login attempts. Review access controls and monitor for intrusions.');
    }

    const errors404 = Object.keys(results.http_404_errors).length;
    if (errors404 > 0) {
        insights.push('🔍 ' + errors404 + ' IP(s) probing non-existent resources. May indicate reconnaissance activity.');
    }

    const suspiciousAgents = Object.keys(results.suspicious_user_agents).length;
    if (suspiciousAgents > 3) {
        insights.push('🤖 Multiple suspicious user agents detected. Likely automated scanning or exploitation attempts.');
    } else if (suspiciousAgents > 0) {
        insights.push('🤖 Suspicious user agent detected. Verify if legitimate.');
    }

    const highFreqIPs = Object.keys(results.high_frequency_ips).length;
    if (highFreqIPs > 0) {
        insights.push('🚨 DoS/DDoS attack pattern detected. Consider blocking IPs at firewall level.');
    }

    // Recommendations
    insights.push('<hr style="margin: 10px 0; border: none; border-top: 1px solid rgba(99,102,241,0.2);">');
    insights.push('💡 <strong>Recommendations:</strong>');
    insights.push('✓ Review firewall rules and access control lists');
    insights.push('✓ Enable multi-factor authentication (MFA)');
    insights.push('✓ Implement intrusion detection/prevention systems');
    insights.push('✓ Schedule incident response review with security team');

    return insights.map(i => `<div class="insight-item">${i}</div>`).join('');
}

// LOAD STATS
async function loadStats() {
    try {
        const res = await fetch(`${API}/stats`);
        const data = await res.json();

        if (res.ok && data.stats) {
            const s = data.stats;
            document.getElementById('stats').innerHTML = `
                <div class="stat-card">
                    <div class="stat-icon">📊</div>
                    <div class="stat-content">
                        <p>Total Analyses</p>
                        <h3>${s.total_analyses}</h3>
                    </div>
                </div>
                <div class="stat-card">
                    <div class="stat-icon">🎯</div>
                    <div class="stat-content">
                        <p>Threats Detected</p>
                        <h3>${s.total_threats_detected}</h3>
                    </div>
                </div>
                <div class="stat-card">
                    <div class="stat-icon">🛡️</div>
                    <div class="stat-content">
                        <p>Avg Risk Score</p>
                        <h3>${s.average_risk_score.toFixed(1)}/100</h3>
                    </div>
                </div>
            `;
        }
    } catch (err) {
        console.error('Stats error:', err);
    }
}

// LOAD HISTORY
async function loadHistory() {
    try {
        const res = await fetch(`${API}/history`);
        const data = await res.json();

        if (res.ok && data.analyses.length > 0) {
            const rows = data.analyses.map(a => `
                <tr>
                    <td>${a.filename}</td>
                    <td><span class="badge">${a.log_type}</span></td>
                    <td>${a.risk_score.toFixed(1)}</td>
                    <td>${a.threats_found}</td>
                    <td>${a.entries_parsed}</td>
                    <td>${new Date(a.timestamp).toLocaleDateString()}</td>
                </tr>
            `).join('');

            document.getElementById('historyContent').innerHTML = `
                <table class="table">
                    <thead class="table-head">
                        <tr>
                            <th>Filename</th>
                            <th>Type</th>
                            <th>Risk</th>
                            <th>Threats</th>
                            <th>Entries</th>
                            <th>Date</th>
                        </tr>
                    </thead>
                    <tbody>${rows}</tbody>
                </table>
            `;
        } else {
            document.getElementById('historyContent').innerHTML = '<div class="empty">No analysis history yet</div>';
        }
    } catch (err) {
        console.error('History error:', err);
    }
}

// LOAD INSIGHTS
async function loadInsights() {
    try {
        const res = await fetch(`${API}/history`);
        const data = await res.json();

        if (res.ok && data.analyses.length > 0) {
            const totalRisk = data.analyses.reduce((s, a) => s + a.risk_score, 0) / data.analyses.length;
            const totalThreats = data.analyses.reduce((s, a) => s + a.threats_found, 0);

            let html = `
                <div class="ai-insights" style="margin-bottom: 30px;">
                    <h4>📊 System Overview</h4>
                    <div class="insight-item">Total analyses performed: <strong>${data.analyses.length}</strong></div>
                    <div class="insight-item">Average risk score: <strong>${totalRisk.toFixed(1)}/100</strong></div>
                    <div class="insight-item">Total threats detected: <strong>${totalThreats}</strong></div>
                </div>

                <div class="ai-insights">
                    <h4>🤖 AI Recommendations</h4>
            `;

            if (totalRisk > 50) {
                html += '<div class="insight-item">🔴 System risk is elevated. Conduct comprehensive security audit.</div>';
            } else {
                html += '<div class="insight-item">🟢 System risk is within acceptable levels.</div>';
            }

            html += `
                    <div class="insight-item">✓ Enable real-time monitoring and alerting</div>
                    <div class="insight-item">✓ Update security policies based on threat patterns</div>
                    <div class="insight-item">✓ Schedule regular penetration testing</div>
                    <div class="insight-item">✓ Train staff on security best practices</div>
                    <div class="insight-item">✓ Maintain detailed audit logs for compliance</div>
                </div>
            `;

            document.getElementById('insightsContent').innerHTML = html;
        } else {
            document.getElementById('insightsContent').innerHTML = '<div class="empty">No data available for insights yet</div>';
        }
    } catch (err) {
        console.error('Insights error:', err);
    }
}

// UTILITIES
function showLoading(show) {
    if (show) {
        document.getElementById('results').innerHTML = '<div class="loading"><div class="spinner"></div><p>Analyzing log file...</p></div>';
    }
}

function showError(msg) {
    const el = document.getElementById('error');
    if (msg) {
        el.textContent = '❌ ' + msg;
        el.classList.add('show');
    } else {
        el.classList.remove('show');
    }
}

// INIT
loadStats();
