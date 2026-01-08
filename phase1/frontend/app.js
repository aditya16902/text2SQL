// API Configuration - automatically detects environment
const API_BASE_URL = window.location.hostname === 'localhost' 
    ? 'http://localhost:8080'
    : `http://${window.location.hostname}:8080`;

console.log('API Base URL:', API_BASE_URL);

// Application State
let currentUser = null;
let currentDatabase = null;
let currentCredentials = null;
let allSchemas = {};
let generatedSQL = '';

// Check authentication on page load
window.addEventListener('DOMContentLoaded', () => {
    const storedCredentials = sessionStorage.getItem('userCredentials');
    
    if (!storedCredentials) {
        window.location.href = 'login.html';
        return;
    }
    
    const credentials = JSON.parse(storedCredentials);
    currentUser = credentials.team;
    currentDatabase = credentials.database;
    currentCredentials = {
        username: credentials.username,
        password: credentials.password
    };
    
    document.getElementById('teamName').textContent = `Team: ${credentials.team.charAt(0).toUpperCase() + credentials.team.slice(1)}`;
    document.getElementById('databaseName').textContent = `Database: ${credentials.database}`;
    
    loadTables();
});

// Utility Functions
function createAuthHeader() {
    const credentials = btoa(`${currentCredentials.username}:${currentCredentials.password}`);
    return { 'Authorization': `Basic ${credentials}` };
}

async function apiCall(endpoint, options = {}) {
    const headers = {
        'Content-Type': 'application/json',
        ...createAuthHeader(),
        ...options.headers
    };
    
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        ...options,
        headers
    });
    
    return await response.json();
}

// Logout
document.getElementById('logoutBtn').addEventListener('click', () => {
    sessionStorage.removeItem('userCredentials');
    window.location.href = 'login.html';
});

// Load Tables
async function loadTables() {
    document.getElementById('tablesList').innerHTML = '<div class="loading">Loading tables...</div>';
    
    try {
        const tablesResponse = await apiCall('/api/tables');
        const schemasResponse = await apiCall('/api/schemas');
        
        if (tablesResponse.success && schemasResponse.success) {
            allSchemas = schemasResponse.schemas;
            displayTables(tablesResponse.tables);
        } else {
            document.getElementById('tablesList').innerHTML = '<div class="error-message">Failed to load tables</div>';
        }
    } catch (error) {
        console.error('Load tables error:', error);
        document.getElementById('tablesList').innerHTML = '<div class="error-message">Error loading tables</div>';
    }
}

function displayTables(tables) {
    const tablesList = document.getElementById('tablesList');
    tablesList.innerHTML = '';
    
    tables.forEach(tableName => {
        const schema = allSchemas[tableName];
        const tableItem = document.createElement('div');
        tableItem.className = 'table-item';
        
        tableItem.innerHTML = `
            <div class="table-item-name">${tableName}</div>
            <div class="table-item-desc">${schema?.description || 'Click to view schema'}</div>
        `;
        
        tableItem.addEventListener('click', () => showTableSchema(tableName));
        tablesList.appendChild(tableItem);
    });
}

function showTableSchema(tableName) {
    const schema = allSchemas[tableName];
    if (!schema) return;
    
    document.getElementById('schemaTableName').textContent = tableName;
    
    const schemaContent = document.getElementById('schemaContent');
    schemaContent.innerHTML = '';
    
    if (schema.description) {
        const desc = document.createElement('div');
        desc.style.marginBottom = '16px';
        desc.style.color = 'var(--text-secondary)';
        desc.style.fontSize = '13px';
        desc.textContent = schema.description;
        schemaContent.appendChild(desc);
    }
    
    schema.columns.forEach(column => {
        const columnDiv = document.createElement('div');
        columnDiv.className = 'column-item';
        
        let html = `<div class="column-name">${column.name}`;
        if (column.is_primary_key) {
            html += '<span class="pk-badge">PK</span>';
        }
        html += `</div><div class="column-type">${column.type}</div>`;
        
        if (column.description) {
            html += `<div class="column-desc">${column.description}</div>`;
        }
        
        columnDiv.innerHTML = html;
        schemaContent.appendChild(columnDiv);
    });
    
    document.getElementById('schemaView').style.display = 'flex';
}

document.getElementById('closeSchemaBtn').addEventListener('click', () => {
    document.getElementById('schemaView').style.display = 'none';
});

document.getElementById('refreshTablesBtn').addEventListener('click', loadTables);

// Generate SQL
document.getElementById('generateBtn').addEventListener('click', async () => {
    const question = document.getElementById('questionInput').value.trim();
    
    if (!question) {
        const sqlError = document.getElementById('sqlError');
        sqlError.textContent = 'Please enter a question';
        sqlError.style.display = 'block';
        return;
    }
    
    document.getElementById('sqlError').style.display = 'none';
    
    const generateBtn = document.getElementById('generateBtn');
    generateBtn.disabled = true;
    generateBtn.textContent = 'Generating...';
    
    document.getElementById('sqlContainer').innerHTML = '<div class="loading">Generating SQL query...</div>';
    
    try {
        const model = document.querySelector('input[name="model"]:checked').value;
        const response = await apiCall('/api/generate-sql', {
            method: 'POST',
            body: JSON.stringify({ question, model })
        });
        
        if (response.success && response.sql) {
            generatedSQL = response.sql;
            document.getElementById('sqlContainer').textContent = response.sql;
            document.getElementById('sqlEditor').value = response.sql;
            
            document.getElementById('copyBtn').style.display = 'inline-block';
            document.getElementById('editSection').style.display = 'block';
            document.getElementById('executeSection').style.display = 'block';
            document.getElementById('resultsSection').style.display = 'none';
        } else {
            const sqlError = document.getElementById('sqlError');
            sqlError.textContent = response.error || 'Failed to generate SQL';
            sqlError.style.display = 'block';
            document.getElementById('sqlContainer').innerHTML = '<div class="placeholder">Your SQL query will appear here...</div>';
        }
    } catch (error) {
        console.error('Generate SQL error:', error);
        const sqlError = document.getElementById('sqlError');
        sqlError.textContent = 'Error generating SQL. Please try again.';
        sqlError.style.display = 'block';
    } finally {
        generateBtn.disabled = false;
        generateBtn.textContent = 'Generate SQL';
    }
});

// Copy SQL
document.getElementById('copyBtn').addEventListener('click', async () => {
    try {
        await navigator.clipboard.writeText(generatedSQL);
        const copyBtn = document.getElementById('copyBtn');
        const originalText = copyBtn.textContent;
        copyBtn.textContent = 'Copied!';
        setTimeout(() => {
            copyBtn.textContent = originalText;
        }, 2000);
    } catch (error) {
        console.error('Failed to copy:', error);
    }
});

// Execute Query
document.getElementById('executeBtn').addEventListener('click', async () => {
    const query = document.getElementById('sqlEditor').value.trim();
    
    if (!query) {
        const resultsError = document.getElementById('resultsError');
        resultsError.textContent = 'Please enter a SQL query';
        resultsError.style.display = 'block';
        return;
    }
    
    document.getElementById('resultsError').style.display = 'none';
    
    const executeBtn = document.getElementById('executeBtn');
    executeBtn.disabled = true;
    executeBtn.textContent = 'Executing...';
    
    document.getElementById('resultsContainer').innerHTML = '<div class="loading">Executing query...</div>';
    document.getElementById('resultsSection').style.display = 'block';
    
    try {
        const response = await apiCall('/api/execute', {
            method: 'POST',
            body: JSON.stringify({ query })
        });
        
        if (response.success) {
            if (response.rows && response.rows.length > 0) {
                displayResults(response);
            } else if (response.rows) {
                document.getElementById('resultsContainer').innerHTML = '<div class="loading">Query executed. No results returned.</div>';
                document.getElementById('rowCount').textContent = '0 rows';
            } else {
                document.getElementById('resultsContainer').innerHTML = `<div class="loading">${response.message || 'Query executed successfully'}</div>`;
            }
        } else {
            const resultsError = document.getElementById('resultsError');
            resultsError.textContent = response.error || 'Query execution failed';
            resultsError.style.display = 'block';
            document.getElementById('resultsContainer').innerHTML = '';
        }
    } catch (error) {
        console.error('Execute query error:', error);
        const resultsError = document.getElementById('resultsError');
        resultsError.textContent = 'Error executing query. Please try again.';
        resultsError.style.display = 'block';
    } finally {
        executeBtn.disabled = false;
        executeBtn.textContent = 'Execute Query';
    }
});

function displayResults(data) {
    document.getElementById('rowCount').textContent = `${data.row_count} row${data.row_count !== 1 ? 's' : ''}`;
    
    const table = document.createElement('table');
    table.className = 'results-table';
    
    const thead = document.createElement('thead');
    const headerRow = document.createElement('tr');
    
    data.columns.forEach(column => {
        const th = document.createElement('th');
        th.textContent = column;
        headerRow.appendChild(th);
    });
    
    thead.appendChild(headerRow);
    table.appendChild(thead);
    
    const tbody = document.createElement('tbody');
    
    data.rows.forEach(row => {
        const tr = document.createElement('tr');
        
        data.columns.forEach(column => {
            const td = document.createElement('td');
            const value = row[column];
            
            if (value === null) {
                td.textContent = 'NULL';
                td.style.color = 'var(--text-secondary)';
                td.style.fontStyle = 'italic';
            } else if (typeof value === 'object') {
                td.textContent = JSON.stringify(value);
            } else {
                td.textContent = value;
            }
            
            tr.appendChild(td);
        });
        
        tbody.appendChild(tr);
    });
    
    table.appendChild(tbody);
    document.getElementById('resultsContainer').innerHTML = '';
    document.getElementById('resultsContainer').appendChild(table);
}
