from flask import Flask

app = Flask(__name__)

@app.route('/sum/<xx>/<yy>')
def sum_number(xx, yy):
    try:
        num_xx = int(xx)
        num_yy = int(yy)

        zz = num_xx + num_yy

        return f"The result of sum between {num_xx} and {num_yy} is {zz}"
    except ValueError:
        return "You are using miss data type for operation"
    
@app.route("/concat/<xx>/<yy>")
def concatenate_string(xx, yy):
    xxyy = xx + yy

    return f"The result concatenate between {xx} and {yy} is {xxyy}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)