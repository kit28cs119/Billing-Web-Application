from flask import Flask, render_template,jsonify,request
from model import db,User,Party,Products,Purchase,PurchaseItems,Bill,BillItems,Customers,Expenses,Role
from flask_cors import CORS
from sqlalchemy import func
from datetime import datetime,date

app = Flask(__name__)

#cors
CORS(app)

#db initialisation
app.config["SQLALCHEMY_DATABASE_URI"] = 'mysql+pymysql://root:@localhost/billing_app'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']= False

db.init_app(app)
with app.app_context():
    db.create_all()
    print("db created")


#Routes
@app.route('/login')
def login():
    return render_template("login.html")
@app.route('/register')
def register():
    return render_template("register.html")
@app.route('/billing')
def billing():
    return render_template("billing.html")
@app.route('/purchase')
def purchase_page():
    return render_template("purchase.html")
@app.route('/purchase_list')
def purchase_list():
    return render_template("purchaseList.html")
@app.route('/customer_list')
def customer_list():
    return render_template("customerList.html")
@app.route('/party_list')
def party_list():
    return render_template("partyList.html")
@app.route('/invoice_list')
def invoice_list():
    return render_template("invoiceList.html")
@app.route('/product_list')
def product_list():
    return render_template("productList.html")
@app.route('/expenses')
def expenses():
    return render_template("expenses.html")

#route for creating new bill
@app.route('/newbill',methods = ['POST'])
def newBill():
    data = request.get_json()
    bill = Bill(
        cus_id = data["cus_id"],
        cus_name = data["cus_name"],
        cus_mobile = data["cus_mobile"],
        date  = datetime.strptime(data['date'], "%Y-%m-%d").date(),
        sub_total = data["sub_total"],
        tax = data["tax"],
        discount = data["discount"],
        total = data["grand_total"],
        status = data["payment_status"],
        mode = data["payment_mode"],
        paid = data["paid"],
        balance = data["balance"]
    )
    db.session.add(bill)
    db.session.commit()

    items = []

    for item in data["items"]:
        bill_item = BillItems(
            bill_id=bill.bill_id,
            product_id=item["product_id"],
            name = item["name"],
            qty=item["qty"],
            unit = item["unit"],
            price = item["price"]
        )
        items.append(bill_item)
        product = Products.query.get(item["product_id"])
        if product :
            product.stock -= item["qty"]
            product.sold += item["qty"]
    
    db.session.add_all(items)
    db.session.commit()
    return jsonify({
        "message" : "saved"
    })

#route for creating new purchase
@app.route('/newpurchase', methods = ['POST'])
def newPurchase():
    data = request.get_json()
    purchase = Purchase(
        party_id = data["party_id"],
        party_name = data["party_name"],
        party_mobile = data["party_mobile"],
        date = datetime.strptime(data['date'], "%Y-%m-%d").date(),
        total = data["grand_total"],
        status = data["payment_status"],
        mode = data["payment_mode"],
        paid = data["paid"],
        balance = data["balance"]
    )
    db.session.add(purchase)
    db.session.commit()
    pur_items = []
    for item in data["items"]:
        p = PurchaseItems(
            purchase_id = purchase.id,
            name = item["name"],
            qty = item["qty"],
            unit = item["unit"],
            buy = item["bprice"],
            sell = item["sprice"]
        )
        pur_items.append(p)
        product = Products(
                name = item["name"],
                stock = item["qty"],
                sold = 0,
                unit = item["unit"],
                buy = item["bprice"],
                sell = item["sprice"]
            )
        db.session.add(product)
        db.session.commit()
        p.product_id = product.product_id
    db.session.add_all(pur_items)
    db.session.commit()
    return jsonify({
        "message" : "saved"
    })

#route for creating new party
@app.route('/party', methods=["POST"])
def createParty():
    data = request.get_json()
    
    # check if party exists
    party = Party.query.filter_by(mobile=data["mobile"]).first()
    if party:
        party.name = data["name"]
        party.address = data["address"]
        db.session.commit()
        return jsonify({
            "message": "updated",
            "party_id": party.party_id,
            "name": party.name,
            "mobile": party.mobile,
            "address": party.address
        })
    
    # create new party
    party = Party(
        name=data["name"],
        mobile=data["mobile"],
        address=data["address"]
    )
    db.session.add(party)
    db.session.commit()

    return jsonify({
        "message": "created",
        "party_id": party.party_id,
        "name": party.name,
        "mobile": party.mobile,
        "address": party.address
    })


#route for creating a new customer
@app.route('/customer',methods = ["POST"])
def createCustomer():
    data = request.get_json()
    customer = Customers.query.filter_by(mobile=data["mobile"]).first()
    if customer:
        customer.name = data["name"]
        db.session.commit()
        return jsonify({
            "message" : "updated",
            "customer_id" : customer.customer_id,
            "name" : customer.name,
            "mobile" : customer.mobile
        }),200
    else:
        customer = Customers(
            name = data["name"],
            mobile = data["mobile"]
        )
        db.session.add(customer)
        db.session.commit()
        return jsonify({
            "message": "created",
            "customer_id": customer.customer_id,
            "name" : customer.name,
            "mobile" : customer.mobile
        }), 201
    

#route for creating expense
@app.route('/expense', methods = ['POST'])
def expense():
    data = request.get_json()
    expense = Expenses(
        rent = data["rent"],
        electricity = data["electricity"],
        salary = data["salary"],
        repair = data["repair"],
        transport = data["transport"],
        self_use = data["self_use"],
        others = data["others"]
    )
    db.session.add(expense)
    db.session.commit()
    return jsonify({
        "message" : "saved"
    })


# route for returning products
@app.route('/products')
def productsForList():
    sort = request.args.get("sort","")
    if sort:
        product = Products.query.all().sort()
    products = Products.query.all()
    if not products:
        return(jsonify({
            "message" : "no products"
        }))
    result = []
    for item in products:
        result.append({
            "product_id":item.product_id,
            "name":item.name,
            'category':item.category,
            "sold" : item.sold,
            "stock":item.stock,
            "unit":item.unit,
            "buy":item.buy,
            "sell":item.sell,
        })
    return(jsonify(result))

#route for returning parties
@app.route('/parties', methods=["GET"])
def getParties():
    parties = Party.query.all()
    result = []
    for party in parties:
        count = Purchase.query.filter_by(party_id = party.party_id).count()
        values = db.session.query(
            func.sum(Purchase.total),
            func.sum(Purchase.paid),
            func.sum(Purchase.balance)
        ).filter(Purchase.party_id == party.party_id).first() 
        result.append({
            "party_id": party.party_id,
            "name": party.name,
            "mobile": party.mobile,
            "address": party.address,
            "visit": count,
            "total":  values[0],
            "paid":  values[1],
            "balance":  values[2]
        })
    return jsonify(result)


#route for returing customers
@app.route('/customers',methods = ['GET'])
def customersForList():
    customers = Customers.query.all()
    result = []
    for c in customers:
        count = Bill.query.filter_by(cus_id = c.customer_id).count()
        values = db.session.query(
            func.sum(Bill.total),
            func.sum(Bill.paid),
            func.sum(Bill.balance)
            ).filter(Bill.cus_id == c.customer_id).first()
        result.append({
            "id" : c.customer_id,
            "name": c.name,
            "mobile" : c.mobile,
            "visit" : count,
            "total": values[0],
            "paid" : values[1],
            "balance" : values[2]
        })
    return jsonify(result)

#route for returning bills
@app.route('/bills',methods = ['GET'])
def billsForList():
    bills = Bill.query.all()
    result = []
    for b in bills:
        items = []
        billItems = BillItems.query.filter(BillItems.bill_id == b.bill_id).all()
        for item in billItems:
            items.append({
                "name": item.name,
                "qty" : item.qty,
                "unit" : item.unit,
                "price" : item.price,
            })
        result.append({
            "id" : b.bill_id,
            "cus_name": b.cus_name,
            "cus_mobile" : b.cus_mobile,
            "date" : b.date.isoformat(),
            "status" : b.status,
            "mode" : b.mode,
            "total": b.total,
            "paid" : b.paid,
            "balance" : b.balance,
            "sub_total" : b.sub_total,
            "tax" : b.tax,
            "discount" : b.discount,
            "items" : items
        })
    
    return jsonify(result)

#route for returning purchases
@app.route('/purchases',methods = ['GET'])
def purchasesForList():
    purchases = Purchase.query.all()
    result = []
    for p in purchases:
        pur_items = PurchaseItems.query.filter(PurchaseItems.purchase_id == p.id).all()
        items = []
        for r in pur_items:
            items.append({
            "product_id" : r.pur_item_id,
            "name" : r.name,
            "qty" : r.qty,
            "unit" :r.unit,
            "buy" : r.buy,
            "sell" : r.sell
        })
        result.append({
            "id" : p.id,
            "party_name": p.party_name,
            "party_mobile" : p.party_mobile,
            'date' : p.date.isoformat(),
            "status" : p.status,
            "mode" : p.mode,
            "total": p.total,
            "paid" : p.paid,
            "balance" : p.balance,
            "products" : items
        })
        
    return jsonify(result)



#route for autocomplete products
@app.route('/products/autocomplete')
def productsAutocomplete():
    q = request.args.get("q"," ")
    products = (
        Products.query
        .filter(Products.name.ilike(f"%{q}%"),Products.stock > 0)
        .limit(10)
        .all()
    )

    result = []

    for p in products:
        result.append({
            "id" : p.product_id,
            "name" : p.name,
            "price" : p.sell
            })

    return jsonify(result)

#route for customer autocomplete
@app.route('/customers/autocomplete')
def customersAutocomplete():
    q = request.args.get("q", " ")
    if q.isdigit():
        customers = (Customers.query.filter(Customers.mobile.like(f"%{q}%")).limit(10).all())
    else:
        customers = (Customers.query
        .filter(Customers.name.ilike(f"%{q}%"))
        .limit(10)
        .all())

    result = []

    for c in customers:
        result.append({
            "id" : c.customer_id,
            "name" : c.name,
            "mobile" : c.mobile
        })

    return jsonify(result)


#route for single products
@app.route('/product/<int:product_id>')
def product(product_id):
    p = Products.query.get(product_id)
    result = {
            "product_id" : p.product_id,
            "name" : p.name,
            "unit" : p.unit,
            "stock" : p.stock,
            "price" : p.sell
            }
    return jsonify(result)

#route for autocomplete party
@app.route('/party/autocomplete')
def partyAutocomplete():
    q = request.args.get("q"," ")
    if q.isdigit():
        party = Party.query.filter(Party.mobile.like(f"%{q}%")).limit(10).all()
    else:
        party = Party.query.filter(Party.name.ilike(f"%{q}%")).limit(10).all()
    result = []
    for p in party:
        result.append({
            "id" : p.party_id,
            "name" : p.name,
            "mobile" : p.mobile,
            "address" : p.address
        })
    return jsonify(result)


#route for updating products
@app.route("/updateproduct" , methods = ['PUT'])
def updateProduct():
    data = request.get_json()
    product = Products.query.get(data["product_id"])
    product.name = data["name"]
    product.stock = data["stock"]
    product.sold = data["sold"]
    product.unit = data["unit"]
    product.buy = data["buy"]
    product.sell = data["sell"]
    db.session.commit()
    return jsonify({
        "message" : "updated",
        "id" : product.product_id,
        "name" : product.name,
        "stock" : product.stock,
        "unit" : product.unit,
        "sold" : product.sold,
        "buy" : product.buy,
        "sell" : product.sell
    })
#route for updating party
@app.route("/updateparty" , methods = ['PUT'])
def updateParty():
    data = request.get_json()
    party = Party.query.get(data["party_id"])
    party.name = data["name"]
    party.mobile = data["mobile"]
    party.address = data["address"]
    db.session.commit()
    return jsonify({
        "message" : "updated",
        "id" : party.party_id,
        "name" : party.name,
        "mobile" : party.mobile,
        "address" : party.address
    })

#route for updating customer
@app.route("/updatecustomer" , methods = ['PUT'])
def updateCustomer():
    data = request.get_json()
    cus = Customers.query.get(data["cus_id"])
    cus.name = data["name"]
    cus.mobile = data["mobile"]
    db.session.commit()
    return jsonify({
        "message" : "updated",
        "id" : cus.customer_id,
        "name" : cus.name,
        "mobile" : cus.mobile,
    })

#route for deleting a product
@app.route('/product/<int:productid>',methods = ['DELETE'])
def deleteProduct(productid):
    product = Products.query.get(productid)
    if product:
        db.session.delete(product)
        db.session.commit()
        return jsonify({
            "message" : "deleted"
        })
    return jsonify({
        "message" : "product not found"
    })


#route for deleting a customer
@app.route('/customer/<int:cusId>',methods = ['DELETE'])
def deleteCustomer(cusId):
    cus = Customers.query.get(cusId)
    if cus:
        db.session.delete(cus)
        db.session.commit()
        return jsonify({
            "message" : "deleted"
        })
    return jsonify({
        "message" : "customer not found"
    })

#route for deleting a party
@app.route('/party/<int:partyId>',methods = ['DELETE'])
def deleteParty(partyId):
    party = Party.query.get(partyId)
    if party:
        db.session.delete(party)
        db.session.commit()
        return jsonify({
            "message" : "deleted"
        })
    return jsonify({
        "message" : "party not found"
    })

#route for deleting a bill
@app.route('/bill/<int:billId>',methods = ['DELETE'])
def deleteBill(billId):
    bill = Bill.query.get(billId)
    if bill:
        db.session.delete(bill)
        db.session.commit()
        return jsonify({
            "message" : "deleted"
        })
    return jsonify({
        "message" : "bill not found"
    })

#route for deleting a purchase
@app.route('/purchase/<int:purId>',methods = ['DELETE'])
def deletePurchase(purId):
    try:
        data = request.get_json()
        pur = db.session.get(Purchase, purId)
        delProduct = data.get("delProducts",False)
        c = 0
    
        if pur:
            if delProduct  == True:
                pur_items = PurchaseItems.query.filter(PurchaseItems.purchase_id == pur.id).all()
                for p in pur_items:
                    prod = Products.query.get(p.product_id)
                    if prod:
                        db.session.delete(prod)
                        c+=1
            db.session.delete(pur)
            db.session.commit()
            return jsonify({
                "message" : "deleted",
                "c" : c
            })
    except Exception as e:
        print(e)
        return jsonify({
        "message" : "Purchase not found"
    })

if __name__=='__main__':
    app.run(debug=True,host="127.0.0.1", port=5000)