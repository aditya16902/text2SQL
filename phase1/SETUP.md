# Setup Checklist

## ☐ Prerequisites
- [ ] Python 3.11+ installed
- [ ] AWS account created
- [ ] Perplexity API key obtained
- [ ] Claude API key obtained (optional)

## ☐ Step 1: Environment Setup
```bash
cd phase1
chmod +x *.sh
./setup_env.sh
```
- [ ] `.env` file created
- [ ] Edit `.env` and add RDS_HOST (placeholder for now)
- [ ] Add PERPLEXITY_API_KEY
- [ ] Add ANTHROPIC_API_KEY (optional)
- [ ] Generate SECRET_KEY: `python -c "import secrets; print(secrets.token_hex(32))"`

## ☐ Step 2: Virtual Environments
```bash
./setup_venv.sh
```
- [ ] Backend venv created
- [ ] Database venv created
- [ ] Dependencies installed

## ☐ Step 3: AWS RDS Setup
Manually create in AWS Console:
- [ ] Go to RDS → Create database
- [ ] Choose: Aurora PostgreSQL or PostgreSQL
- [ ] Version: 15.x
- [ ] Template: Free tier or Dev/Test
- [ ] Instance: db.t3.micro
- [ ] DB name: postgres
- [ ] Master username: postgres
- [ ] Master password: (save this)
- [ ] Public access: Yes
- [ ] Security group: Allow 5432 from your IP
- [ ] Wait for "Available" status
- [ ] Copy endpoint (e.g., xxx.region.rds.amazonaws.com)

## ☐ Step 4: Update Configuration
```bash
nano .env
```
- [ ] Update RDS_HOST with endpoint from Step 3
- [ ] Update RDS_PASSWORD with master password
- [ ] Save file

## ☐ Step 5: Setup Databases
```bash
cd database
source venv/bin/activate
python setup_databases.py
deactivate
cd ..
```
- [ ] 3 databases created (sales_db, marketing_db, operations_db)
- [ ] 15 tables created
- [ ] Sample data populated
- [ ] No errors in output

## ☐ Step 6: Start Application
```bash
./start.sh
```
- [ ] Backend starts on port 8080
- [ ] Frontend starts on port 3000
- [ ] No errors in logs

## ☐ Step 7: Test Application
- [ ] Open http://localhost:3000
- [ ] Login page appears
- [ ] Login as sales/sales123
- [ ] Redirected to app page
- [ ] Tables appear in sidebar
- [ ] Click a table to view schema
- [ ] Generate SQL query
- [ ] Execute query
- [ ] See results

## ☐ Step 8: Test Other Teams
- [ ] Logout
- [ ] Login as marketing/marketing123
- [ ] Verify marketing tables appear
- [ ] Test query generation
- [ ] Logout
- [ ] Login as operations/operations123
- [ ] Verify operations tables appear
- [ ] Test query generation

## ✅ Setup Complete!

If all checkboxes are checked, your Text2SQL is ready to use!

## 🐛 Common Issues

**Can't connect to RDS**
- Check security group allows port 5432
- Verify endpoint in .env
- Test: `psql -h YOUR_ENDPOINT -U postgres -d postgres`

**Backend won't start**
- Check logs: `tail -f logs/backend.log`
- Verify .env file exists
- Check all API keys are set

**No tables appear**
- Check database setup completed
- Verify RDS credentials in .env
- Check backend logs for database errors

**SQL generation fails**
- Verify API keys in .env
- Check internet connection
- Test API keys manually

---

**Need Help?** Check README.md for troubleshooting
