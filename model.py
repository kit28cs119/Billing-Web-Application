from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Role(db.Model):
    __tablename__ = "roles"
    role_id = db.Column(db.Integer,primary_key = True)
    name = db.Column(db.String(50))
    is_visible = db.Column(db.Integer)


class User(db.Model):
    __tablename__ = "users"
    user_id = db.Column(db.Integer,primary_key = True)
    name = db.Column(db.String(50))
    mobile = db.Column(db.Integer, unique=True, nullable=False)
    password = db.Column(db.String(100))
    role_id = db.Column(db.Integer,db.ForeignKey("roles.role_id"))
    created_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime)



class gst(db.Model):
    __tablename__ = "gst"
    id = db.Column(db.Integer,primary_key = True)
    gst_per = db.Column(db.Numeric(3,2),nullable = False)

class Products(db.Model):
    __tablename__ = "products"
    product_id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    gst = db.Column(db.Integer,db.ForiegnKey("gst.id"))
    sold = db.Column(db.Numeric(10,2), nullable=False)
    stock = db.Column(db.Numeric(10,2), nullable=False)
    unit = db.Column(db.String(10), nullable=False)
    buy = db.Column(db.Numeric(10, 2), nullable=False)
    sell = db.Column(db.Numeric(10, 2), nullable=False)
    entry_by = db.Column(db.Integer)
    updated_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime)



class Party(db.Model):
    __tablename__ = "party"
    party_id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(50), nullable=False)
    mobile = db.Column(db.String(10), unique=True, nullable=False)
    address = db.Column(db.String(200), nullable=False)
    entry_by = db.Column(db.Integer)
    updated_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime)

class Purchase(db.Model):
    __tablename__ = "purchase"
    id = db.Column(db.Integer, primary_key = True)
    party_id = db.Column(db.Integer)
    party_name = db.Column(db.String(50),nullable = False)
    party_mobile = db.Column(db.String(10),nullable = False)
    date = db.Column(db.Date,nullable = False)
    total = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.String(20), nullable=False)
    mode = db.Column(db.String(20), nullable=False)
    paid = db.Column(db.Numeric(10, 2), nullable=False)
    balance = db.Column(db.Numeric(10, 2), nullable=False)
    entry_by = db.Column(db.Integer)
    updated_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime)


    #cascade for deleting.....
    items = db.relationship(
        "PurchaseItems",
        backref="purchase",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

class PurchaseItems(db.Model):
    __tablename__ = "purchaseitems"
    pur_item_id = db.Column(db.Integer,primary_key = True)
    purchase_id = db.Column(db.Integer, db.ForeignKey("purchase.id",ondelete = "CASCADE"))
    product_id = db.Column(db.Integer)
    name = db.Column(db.String(50),nullable = False)
    qty = db.Column(db.Numeric(10,2), nullable=False)
    unit = db.Column(db.String(10),nullable = False)
    buy = db.Column(db.Numeric(10, 2), nullable=False)
    sell = db.Column(db.Numeric(10, 2), nullable=False)
    entry_by = db.Column(db.Integer)
    updated_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime)


class Customers(db.Model):
    __tablename__ = "customers"
    customer_id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(50), nullable=False)
    mobile = db.Column(db.String(10), unique=True, nullable=False)
    entry_by = db.Column(db.Integer)
    updated_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime)

class Bill(db.Model):
    __tablename__ = "bill"
    bill_id = db.Column(db.Integer,primary_key = True)
    cus_id = db.Column(db.Integer)
    cus_name = db.Column(db.String(50),nullable = False)
    cus_mobile = db.Column(db.String(10),nullable = False)
    date = db.Column(db.Date,nullable=False)
    sub_total = db.Column(db.Numeric(10, 2), nullable=False)
    tax = db.Column(db.Numeric(10, 2), nullable=False)
    discount = db.Column(db.Numeric(10, 2), nullable=False)
    total = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.String(20), nullable=False)
    mode = db.Column(db.String(20), nullable=False)
    paid = db.Column(db.Numeric(10, 2), nullable=False)
    balance = db.Column(db.Numeric(10, 2), nullable=False)
    entry_by = db.Column(db.Integer)
    updated_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime)

    #cascade for deleting.....
    items = db.relationship(
        "BillItems",
        backref="bill",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

class BillItems(db.Model):
    __tablename__ = "bill_items"
    bill_item_id = db.Column(db.Integer,primary_key = True)
    bill_id = db.Column(db.Integer,db.ForeignKey("bill.bill_id", ondelete="CASCADE"), nullable=False)
    product_id = db.Column(db.Integer)
    name = db.Column(db.String(50),nullable = False)
    qty = db.Column(db.Numeric(10,2), nullable=False)
    unit = db.Column(db.String(10),nullable = False)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    entry_by = db.Column(db.Integer)
    updated_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime)

class Expenses(db.Model):
    __tablename__ = "expenses"
    expense_id = db.Column(db.Integer,primary_key=True)
    rent = db.Column(db.Integer)
    electricity = db.Column(db.Integer)
    salary = db.Column(db.Integer)
    repair = db.Column(db.Integer)
    transport = db.Column(db.Integer)
    self_use = db.Column(db.Integer)
    others = db.Column(db.Integer)
    entry_by = db.Column(db.Integer)
    updated_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)
    updated_at = db.Column(db.DateTime)