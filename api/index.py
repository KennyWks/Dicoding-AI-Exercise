from flask import Flask, request, jsonify
import joblib
 
# Inisialisasi aplikasi Flask
app = Flask(__name__)
 
# Memuat model yang telah disimpan
joblib_model = joblib.load('D:/Latihan/Dicoding/model/logreg_model.joblib') # Pastikan path file sesuai dengan penyimpanan Anda
 
@app.route('/predict', methods=['POST'])
def predict():
    print("Received request with data:", request.json)  # Debug: Print data yang diterima
    data = request.json['data']  # Mengambil data dari request JSON
    prediction = joblib_model.predict(data)  # Melakukan prediksi (harus dalam bentuk 2D array)
    # return jsonify({'prediction': prediction.tolist()})

    data = prediction.tolist()
    result = ''
    if (data[0] == 0):
        result = 'Penguin'
    else:
        result = 'Not Penguin'
    
    return jsonify({'prediction': result})
 
if __name__ == '__main__':
    app.run(debug=True)