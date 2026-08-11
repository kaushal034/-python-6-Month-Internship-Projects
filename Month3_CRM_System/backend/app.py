from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
from functools import wraps
from flask_cors import CORS

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///crm.db"
app.config["JWT_SECRET_KEY"] = "change-me-in-production"
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=8)
db = SQLAlchemy(app); JWTManager(app); CORS(app)

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True); username=db.Column(db.String(80),unique=True,nullable=False)
    email=db.Column(db.String(150),unique=True,nullable=False); password_hash=db.Column(db.String(255),nullable=False)
    role=db.Column(db.String(30),default="sales_rep")

class Customer(db.Model):
    id=db.Column(db.Integer,primary_key=True); name=db.Column(db.String(120),nullable=False)
    email=db.Column(db.String(150)); phone=db.Column(db.String(40)); company=db.Column(db.String(120)); notes=db.Column(db.Text)

class Lead(db.Model):
    id=db.Column(db.Integer,primary_key=True); customer_id=db.Column(db.Integer,db.ForeignKey("customer.id"),nullable=False)
    status=db.Column(db.String(30),default="New"); assigned_to=db.Column(db.Integer,db.ForeignKey("user.id")); notes=db.Column(db.Text)
    customer=db.relationship("Customer"); assignee=db.relationship("User")

class Interaction(db.Model):
    id=db.Column(db.Integer,primary_key=True); lead_id=db.Column(db.Integer,db.ForeignKey("lead.id"),nullable=False)
    interaction_type=db.Column(db.String(30),nullable=False); description=db.Column(db.Text,nullable=False)
    date=db.Column(db.DateTime,default=datetime.utcnow); lead=db.relationship("Lead")

with app.app_context():
    db.create_all()
    if not User.query.filter_by(username="admin").first():
        db.session.add(User(username="admin",email="admin@crm.local",password_hash=generate_password_hash("admin123"),role="admin"))
        db.session.commit()

def serialize_user(u): return {"id":u.id,"username":u.username,"email":u.email,"role":u.role}
def serialize_customer(c): return {"id":c.id,"name":c.name,"email":c.email,"phone":c.phone,"company":c.company,"notes":c.notes}
def serialize_lead(l): return {"id":l.id,"customer_id":l.customer_id,"customer":l.customer.name if l.customer else None,
                               "status":l.status,"assigned_to":l.assigned_to,"assigned_username":l.assignee.username if l.assignee else None,"notes":l.notes}
def serialize_interaction(i): return {"id":i.id,"lead_id":i.lead_id,"interaction_type":i.interaction_type,
                                      "description":i.description,"date":i.date.isoformat()}

def admin_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*a,**kw):
        u=User.query.get(int(get_jwt_identity()))
        if not u or u.role!="admin": return jsonify({"error":"Admin access required"}),403
        return fn(*a,**kw)
    return wrapper

@app.post("/api/auth/signup")
def signup():
    d=request.get_json() or {}
    if not d.get("username") or not d.get("email") or not d.get("password"): return jsonify({"error":"username, email and password are required"}),400
    if User.query.filter((User.username==d["username"])|(User.email==d["email"])).first(): return jsonify({"error":"User already exists"}),409
    u=User(username=d["username"],email=d["email"],password_hash=generate_password_hash(d["password"]),role="sales_rep")
    db.session.add(u); db.session.commit()
    return jsonify(serialize_user(u)),201

@app.post("/api/auth/login")
def login():
    d=request.get_json() or {}; u=User.query.filter_by(email=d.get("email")).first()
    if not u or not check_password_hash(u.password_hash,d.get("password","")): return jsonify({"error":"Invalid credentials"}),401
    return jsonify({"access_token":create_access_token(identity=str(u.id)),"user":serialize_user(u)})

@app.get("/api/customers")
@jwt_required()
def customers():
    return jsonify([serialize_customer(x) for x in Customer.query.order_by(Customer.id.desc()).all()])

@app.post("/api/customers")
@jwt_required()
def add_customer():
    d=request.get_json() or {}; 
    if not d.get("name"): return jsonify({"error":"name is required"}),400
    c=Customer(name=d["name"],email=d.get("email"),phone=d.get("phone"),company=d.get("company"),notes=d.get("notes"))
    db.session.add(c); db.session.commit(); return jsonify(serialize_customer(c)),201

@app.route("/api/customers/<int:id>",methods=["GET","PUT","DELETE"])
@jwt_required()
def customer_detail(id):
    c=Customer.query.get_or_404(id)
    if request.method=="GET": return jsonify(serialize_customer(c))
    if request.method=="DELETE": db.session.delete(c); db.session.commit(); return "",204
    d=request.get_json() or {}
    for k in ["name","email","phone","company","notes"]:
        if k in d: setattr(c,k,d[k])
    db.session.commit(); return jsonify(serialize_customer(c))

@app.get("/api/leads")
@jwt_required()
def leads():
    q=Lead.query
    if request.args.get("status"): q=q.filter_by(status=request.args["status"])
    if request.args.get("assigned_to"):
        q=q.filter_by(assigned_to=int(request.args["assigned_to"]))
    return jsonify([serialize_lead(x) for x in q.order_by(Lead.id.desc()).all()])

@app.post("/api/leads")
@jwt_required()
def add_lead():
    d=request.get_json() or {}
    if not d.get("customer_id"): return jsonify({"error":"customer_id is required"}),400
    if not Customer.query.get(d["customer_id"]): return jsonify({"error":"Customer not found"}),404
    l=Lead(customer_id=d["customer_id"],status=d.get("status","New"),assigned_to=d.get("assigned_to"),notes=d.get("notes"))
    db.session.add(l); db.session.commit(); return jsonify(serialize_lead(l)),201

@app.route("/api/leads/<int:id>",methods=["GET","PUT","DELETE"])
@jwt_required()
def lead_detail(id):
    l=Lead.query.get_or_404(id)
    if request.method=="GET": return jsonify(serialize_lead(l))
    if request.method=="DELETE": db.session.delete(l); db.session.commit(); return "",204
    d=request.get_json() or {}
    for k in ["customer_id","status","assigned_to","notes"]:
        if k in d: setattr(l,k,d[k])
    db.session.commit(); return jsonify(serialize_lead(l))

@app.get("/api/interactions")
@jwt_required()
def interactions():
    q=Interaction.query
    if request.args.get("lead_id"): q=q.filter_by(lead_id=int(request.args["lead_id"]))
    return jsonify([serialize_interaction(x) for x in q.order_by(Interaction.date.desc()).all()])

@app.post("/api/interactions")
@jwt_required()
def add_interaction():
    d=request.get_json() or {}
    if not d.get("lead_id") or not d.get("interaction_type") or not d.get("description"): return jsonify({"error":"lead_id, interaction_type and description are required"}),400
    if not Lead.query.get(d["lead_id"]): return jsonify({"error":"Lead not found"}),404
    i=Interaction(lead_id=d["lead_id"],interaction_type=d["interaction_type"],description=d["description"])
    db.session.add(i); db.session.commit(); return jsonify(serialize_interaction(i)),201

@app.get("/api/dashboard")
@jwt_required()
def dashboard():
    return jsonify({
        "total_customers":Customer.query.count(),
        "total_leads":Lead.query.count(),
        "leads_by_status":{s:Lead.query.filter_by(status=s).count() for s in ["New","Contacted","Qualified","Won","Lost"]},
        "recent_interactions":[serialize_interaction(x) for x in Interaction.query.order_by(Interaction.date.desc()).limit(10).all()]
    })

if __name__=="__main__": app.run(debug=True,port=5001)
