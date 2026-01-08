# Text2SQL Phase 1 - Natural Language to SQL

Convert natural language questions into SQL queries using AI.

## 🚀 Quick Start

### 1. Setup Environment
```bash
cd phase1
chmod +x *.sh
./setup_env.sh
```

Edit `.env` with your values:
- RDS endpoint (after creating in AWS)
- API keys (Perplexity, Claude)
- Passwords

### 2. Setup Virtual Environments
```bash
./setup_venv.sh
```

### 3. Create AWS RDS Instance
Manually create PostgreSQL instance in AWS Console:
- Engine: Aurora PostgreSQL / PostgreSQL
- Version: 15.x
- Instance: db.t3.micro (for POC)
- Public access: Yes (for POC)
- Note the endpoint

### 4. Setup Databases
```bash
cd database
source venv/bin/activate
python setup_databases.py
deactivate
cd ..
```

### 5. Start Application
```bash
./start.sh
```

Open: **http://localhost:3000**

## 📁 Project Structure

```
phase1/
├── .env.example          # Environment template
├── setup_env.sh          # Setup .env
├── setup_venv.sh         # Setup virtual environments
├── start.sh              # Start servers
├── stop.sh               # Stop servers
│
├── backend/              # FastAPI backend
│   ├── config.py         # Configuration from .env
│   ├── database.py       # Database utilities
│   ├── llm.py           # LLM integration
│   ├── main.py          # FastAPI app
│   └── requirements.txt
│
├── frontend/             # HTML/JS frontend
│   ├── login.html       # Login page
│   ├── login.js
│   ├── app.html         # Main app
│   ├── app.js
│   ├── styles.css
│   └── server.py
│
├── database/             # Database setup
│   ├── sales_schema.sql
│   ├── marketing_schema.sql
│   ├── operations_schema.sql
│   ├── setup_databases.py
│   └── requirements.txt
│
└── logs/                 # Log files
```

## 🔐 Credentials

Default team credentials (in `.env`):
- **Sales**: sales / sales123
- **Marketing**: marketing / marketing123
- **Operations**: operations / operations123

## 🗄️ Databases

Three databases with 5 tables each:

**sales_db:**
- customers, products, orders, order_items, payments

**marketing_db:**
- campaigns, leads, email_metrics, ad_spend, conversions

**operations_db:**
- suppliers, warehouses, inventory, shipments, returns

## 🎯 Example Questions

**Sales:**
- Show me all customers from New York
- What are the top 5 products by revenue?
- List completed orders from last month

**Marketing:**
- Show all active campaigns
- What's the conversion rate per campaign?
- List leads from Google Ads

**Operations:**
- Which products need reordering?
- Show all shipments in transit
- List pending returns

## 🛠️ Commands

```bash
# Setup
./setup_env.sh           # Create .env
./setup_venv.sh          # Setup virtual environments

# Run
./start.sh               # Start servers
./stop.sh                # Stop servers

# Logs
tail -f logs/backend.log
tail -f logs/frontend.log

# Database
cd database
source venv/bin/activate
python setup_databases.py
```

## 🔧 Configuration

All configuration in `.env`:
- Database credentials
- API keys
- Team passwords
- Ports and CORS settings

## 📊 Tech Stack

- **Backend**: FastAPI, Python 3.11, psycopg2
- **Frontend**: HTML, CSS, Vanilla JavaScript
- **Database**: PostgreSQL (AWS RDS)
- **LLMs**: Perplexity, Claude Sonnet 4
- **Auth**: HTTP Basic Auth (POC)

## 🐛 Troubleshooting

### Backend won't start
- Check `.env` has correct RDS endpoint
- Check API keys are valid
- View logs: `tail -f logs/backend.log`

### Frontend can't connect
- Ensure backend is running: `curl http://localhost:8080/health`
- Check CORS settings in `.env`

### Database connection fails
- Verify RDS endpoint in `.env`
- Check RDS security group allows your IP
- Test connection manually

### Virtual environment issues
- Recreate: `rm -rf */venv && ./setup_venv.sh`
- Manual install: `cd backend && source venv/bin/activate && pip install -r requirements.txt`

## 🔒 Security Notes

This is a POC. For production:
- [ ] Use proper password hashing
- [ ] Implement JWT tokens
- [ ] Enable HTTPS
- [ ] Restrict database access
- [ ] Add rate limiting
- [ ] Use secrets manager
- [ ] Enable audit logging

## 📝 API Documentation

Once running, visit: http://localhost:8080/docs

## 🎓 Next Steps

1. Create RDS instance in AWS
2. Update `.env` with endpoint
3. Run database setup
4. Start application
5. Login and test queries!

---

**Status**: POC Complete  
**Version**: 1.0.0
