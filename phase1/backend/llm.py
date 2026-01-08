"""
LLM integration for SQL generation
"""

import httpx
from typing import Dict, Any
from config import (
    PERPLEXITY_API_KEY,
    PERPLEXITY_MODEL,
    PERPLEXITY_API_URL,
    ANTHROPIC_API_KEY,
    CLAUDE_MODEL,
)


def create_system_prompt(database: str, schemas: Dict[str, Any]) -> str:
    """Create system prompt for SQL generation"""
    prompt = f"""You are an expert SQL query generator for PostgreSQL.

Database: {database}

Available Tables:
"""
    
    for table_name, schema in schemas.items():
        prompt += f"\n{table_name}"
        if schema.get('description'):
            prompt += f" - {schema['description']}"
        prompt += "\nColumns:\n"
        
        for col in schema['columns']:
            col_desc = f"  {col['name']} ({col['type']})"
            if col['is_primary_key']:
                col_desc += " [PK]"
            if col.get('description'):
                col_desc += f" - {col['description']}"
            prompt += col_desc + "\n"
    
    prompt += """
Rules:
1. Generate ONLY valid PostgreSQL SELECT queries
2. Use JOINs when querying related tables
3. Use WHERE clauses for filtering
4. Use aggregate functions (COUNT, SUM, AVG) when needed
5. Use GROUP BY with aggregates
6. Use ORDER BY for sorting
7. Use LIMIT for top N results
8. Return ONLY the SQL query, no explanations
9. Do NOT use markdown or code blocks
10. The query should be executable directly

Return only the SQL query.
"""
    
    return prompt


def generate_sql_with_perplexity(
    question: str,
    database: str,
    schemas: Dict[str, Any]
) -> Dict[str, Any]:
    """Generate SQL using Perplexity API"""
    try:
        system_prompt = create_system_prompt(database, schemas)
        
        headers = {
            'Authorization': f'Bearer {PERPLEXITY_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            'model': PERPLEXITY_MODEL,
            'messages': [
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': f"Generate SQL for: {question}"}
            ],
            'temperature': 0.1,
            'max_tokens': 500
        }
        
        with httpx.Client(timeout=30.0) as client:
            response = client.post(PERPLEXITY_API_URL, json=payload, headers=headers)
            response.raise_for_status()
        
        data = response.json()
        sql_query = data['choices'][0]['message']['content'].strip()
        sql_query = clean_sql_response(sql_query)
        
        return {
            'success': True,
            'sql': sql_query,
            'model': PERPLEXITY_MODEL
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': f'Perplexity API error: {str(e)}'
        }


def generate_sql_with_claude(
    question: str,
    database: str,
    schemas: Dict[str, Any]
) -> Dict[str, Any]:
    """Generate SQL using Claude API"""
    try:
        from anthropic import Anthropic
        
        client = Anthropic(api_key=ANTHROPIC_API_KEY)
        system_prompt = create_system_prompt(database, schemas)
        
        message = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=1000,
            temperature=0.1,
            system=system_prompt,
            messages=[
                {
                    'role': 'user',
                    'content': f"Generate SQL for: {question}"
                }
            ]
        )
        
        sql_query = message.content[0].text.strip()
        sql_query = clean_sql_response(sql_query)
        
        return {
            'success': True,
            'sql': sql_query,
            'model': CLAUDE_MODEL
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': f'Claude API error: {str(e)}'
        }


def clean_sql_response(sql: str) -> str:
    """Clean SQL response"""
    # Remove markdown
    if '```sql' in sql:
        sql = sql.split('```sql')[1].split('```')[0]
    elif '```' in sql:
        sql = sql.split('```')[1].split('```')[0]
    
    # Remove common prefixes
    prefixes = ['Here is the SQL query:', 'SQL Query:', 'Query:']
    for prefix in prefixes:
        if sql.strip().startswith(prefix):
            sql = sql.replace(prefix, '', 1)
    
    return sql.strip()


def generate_sql(
    question: str,
    database: str,
    schemas: Dict[str, Any],
    model: str = 'perplexity'
) -> Dict[str, Any]:
    """Main SQL generation function"""
    if model.lower() == 'claude':
        return generate_sql_with_claude(question, database, schemas)
    else:
        return generate_sql_with_perplexity(question, database, schemas)
