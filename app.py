from flask import Flask ,render_template,request,redirect,url_for,send_file
from flask_mysqldb import MySQL

app=Flask(__name__)
app.config["MYSQL_HOST"]="localhost"
app.config["MYSQL_USER"]="root"
app.config["MYSQL_PASSWORD"]=""
app.config["MYSQL_DB"]="group - 8"

mysql=MySQL(app)

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/about")
def about():
    return render_template("About-product.html")
@app.route("/add")
def add_product():
    return render_template("Add-product.html")
@app.route("/list")
def list_product():
    cur=mysql.connection.cursor()
    cur.execute("SELECT * FROM products ORDER BY product_id DESC")
    deta =cur.fetchall()
    cur.close()
    return render_template("list-product.html ", products=deta)

@app.route("/add", methods=["GET", "POST"])
def add_student():
    print(request.method)
    if request.method == "POST":
        # print(request.form)
        name = request.form["name"]
        # userproduct = request.form["userproduct"]S
        price= request.form["price"]
        quantity=request.form["quantity"]

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO products (product_name, product_price, product_quantity) VALUES (%s, %s, %s)", (name,price,quantity))
        mysql.connection.commit()
        cur.close()
        return redirect(url_for("list_product"))
    return render_template("Add-product.html")
@app.route('/Products/edit-product/<int:product_id>', methods=['GET', 'POST'])
def edit_products(product_id):
    # Fetch student by id, then update logic here
    print(request.method)
    if request.method == "GET":
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM products WHERE product_id = %s",(product_id,))
        data = cur.fetchone()
        cur.close()
        return render_template("edit-product.html", product=data)
    return redirect(url_for('list_product'))
@app.route('/Products/update_product', methods=['POST', 'GET'])
def update_products():
    # Fetch student by id, then update logic here
    print(request.form)
    if request.method == 'POST':
        id = request.form['id']
        name = request.form['name']
        price = request.form['price']
        quantity = request.form['quantity']
        

        cur = mysql.connection.cursor()
        cur.execute("""
            UPDATE products 
            SET product_name = %s, product_price = %s, product_quantity = %s
            WHERE product_id = %s
        """, (name, price, quantity, id))
        mysql.connection.commit()   # ✅ commit on connection, not cursor
        cur.close()

        return redirect(url_for('list_product'))  
    # return redirect("../students/list-students")

@app.route('/products/delete<int:product_id>', methods=['GET', 'POST'])

def delete_product(product_id):
    # Delete student from DB logic here
    print(request.method)
    cur = mysql.connection.cursor()
    cur.execute(f"DELETE FROM products WHERE product_id ={product_id};")
    mysql.connection.commit()
    cur.close()
    # return redirect("../list_product")
    return redirect(url_for('list_product'))










@app.route('/Products/search', methods=['GET', 'POST'])
def search_products():
    if request.method == "POST":
        search_term = request.form["search"]

        cur = mysql.connection.cursor()
        # Search by product name (you can also add price/quantity if needed)
        query = "SELECT * FROM products WHERE product_name LIKE %s"
        cur.execute(query, ("%" + search_term + "%",))
        results = cur.fetchall()
        cur.close()

        return render_template("search-results.html", products=results, search=search_term)

    return render_template("search.html")


@app.route("/list-products", methods=["GET"])
def list_products():
    search_query = request.args.get("q")
    selected_brand = request.args.get("brand")

    cur = mysql.connection.cursor()

    sql = "SELECT * FROM products WHERE 1=1"
    params = []
   

    # Filter by search query
    if search_query:
        sql += " AND product_name LIKE %s"
        params.append("%" + search_query + "%")

    # Filter by selected brand
    if selected_brand and selected_brand != "All":
        sql += " AND brand = %s"
        params.append(selected_brand)

    sql += " ORDER BY product_id DESC"
    cur.execute(sql, tuple(params))
    data = cur.fetchall()

    # Get all brands for the dropdown
    cur.execute("SELECT DISTINCT brand FROM laptop")
    brands = [row[0] for row in cur.fetchall()]

    cur.close()

    return render_template("list-product.html", products=data, brand=brands)



    



if __name__=="__main__":
    app.run(debug=True)