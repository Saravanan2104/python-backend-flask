from flask import Flask,jsonify
import pymysql

app = Flask(__name__)

db_config = {
        'host':'database-1.c1g4gawc6tow.ap-south-1.rds.amazonaws.com',
        'user':'admin',
    'password':'12345678',
    'database':'student',
    'port':3306,
    'cursorclass':pymysql.cursors.DictCursor
}

def connection_db():
    try:
        connection = pymysql.connect(**db_config)

        return connection
    except Exception as e:
        print(e)
        return None

@app.route("/table_create",methods=["GET","POST"])
def table_creation():
    
    connection = connection_db()
    if not connection:
        return jsonify({
            'status':'error',
            'message': 'db connection failed'
        })
    print(type(connection))
    try:
        with connection.cursor() as cursor:
            print(type(connection))
            create_query = """create table if not exists user(
            id INT ,
            name VARCHAR(100))"""
            cursor.execute(create_query)
            connection.commit()
        return jsonify({
            'status':'success',
            'message':'Table users created successfully'
            }),200

    except Exception as e:
        return jsonify({
            'status':'jumbalakka error ',
            'message':str(e)
            })
    finally:
        if connection:
            connection.close()

@app.route("/add_user",methods=["POST"])
def add_user():
    connection = connection_db()

    if not connection:
        return jsonify({
            'status':'error',
            'message':'DB connection failed'
        })

    try:
        data = request.get_json()
        user_id = data['id']
        name = data['name']

        with connection.cursor() as cursor:
            query = """INSERT INTO user(id,name)
            VALUES(%s,%s)
            """

            cursor.execute(query,(user_id,name))
            connection.commit()

        return jsonify({
            'status':'success',
            'message':'User added successfully'
            })

    except Exception as e:
        return jsonify({
            'status' : 'error',
            'message' : str(e)
            })
    finally:
        if connection:
            connection.close()


@app.route("/users",methods=['GET'])
def get_users():
    try:
        connection = connection_db()
        with connection.cursor() as curser:
            sql = 'SELECT * from user'
            curser.execute(sql)
            result = curser.fetchall()

            return jsonify({
                'status':'success',
                'data':result,
                })
    except Exception as e:
        return jsonify({
            'status':'error',

            'message':str(e)
        }),500
    finally:
        if connection:
            connection.close()
            
if __name__ == "__main__":
    app.run(host= '0.0.0.0' , port = 5000 ,debug=True)
