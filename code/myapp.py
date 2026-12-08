from flask import Flask , render_template, url_for
Myapp = Flask(__name__)
products = [
    {
        "id": 1,
        "name": "หูฟังgamer",
        "price": 599.99,
        "description": "หูฟังสำหรับเกมเมอร์ที่มาพร้อมกับเสียงที่ทรงพลังและคุณภาพสูง",
        "image": "../static/images/headphone.png",
        "category": "อุปกรณ์เสริม-อุปกรณ์เกมมิ่ง,ไมค์ติดตั้งกับหูฟัง" ,
        "stock": 100 ,
        "detail": " เหมาะสำหรับการเล่นเกมและฟังเพลงเวลาเหงาอยู่คนเดียว"
    },

    {
        "id": 2,
        "name": "โน้ตบุ๊กทำงาน",
        "price": 1299.99,
        "description": "โน้ตบุ๊กสำหรับการทำงานกับประสิทธิภาพการใช้งานดีและความทนทานสูง",
        "image": "../static/images/notebook.png",
        "category": "อุปกรณ์เสริม-โน้ตบุ๊ก,คีย์บอร์ด" ,
        "stock": 75 ,
        "detail": " เหมาะสำหรับการใช้งานในทุกๆ สถานการณ์"
    },
    {
        "id": 3,
        "name": "smartphone",
        "price": 2999.99,
        "description": "สมาร์ทโฟนสำหรับการใช้งานทั่วไปกับประสิทธิภาพสูงและคุณภาพสูง",
        "image": "../static/images/smartphone.png",
        "category": "อุปกรณ์เสริม-สมาร์ทโฟน,หูฟังไร้สาย" ,
        "stock": 200 ,
        "detail": " เหมาะสำหรับการใช้งานในทุกๆ สถานการณ์"
    },
    {
        "id": 4,
        "name": "smartwatch",
        "price": 999.99,
        "description": "นาฬิกาสมาร์ทสำหรับการใช้งานทั่วไปและสามารถใช้ในการตรวจสุขภาพได้",
        "image": "../static/images/smartwatch.png",
        "category": "อุปกรณ์เสริม-นาฬิกาสมาร์ท" ,
        "stock": 150 ,
        "detail": " เหมาะสำหรับการใช้งานในทุกๆ สถานการณ์และดีต่อสุขภาพ"
    },
]
@Myapp.route('/')
def first():
    return render_template('index.html', products=products)
if __name__ == '__main__':
    Myapp.run(debug=True)
    
@Myapp.route('/')
def first():
    return render_template('index.html', products=products)
if __name__ == '__main__':
    Myapp.run(debug=True)