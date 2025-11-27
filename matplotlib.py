import streamlit as st
import matplotlib.pyplot as plt

#buat data sample
months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
product_A_sales = [10,20,15,25,30,45,40,50,60,55,65,70]
product_B_sales = [5,10,8,15,18,20,22,30,25,35,40,45]

#layout streamlit
st.title("Visualisasi Penjualan Produk")
st.sidebar.header("Pengaturan Grafik")
option = st.sidebar.selectbox("Pilih Tipe Visualisasi", ("Single Line Plot",
                                                         "Mutiple & Customizations",
                                                         "Jenis Garis untuk Menunjukan Tren", "Subplot"
                                                         ))
#Identitas Kelompok
st.caption("Praktikum 3 - Matplotlib Line Chart")
st.markdown("""
Kelompok 31:
- Muhammad Lutfi Alfian (0110222078)
- Ahmad Yasin (0110222094)
- Farhan Ijayansyah (0110222098)
""")

# single line plot
def line_plot():
    fig, ax = plt.subplots()
    ax.plot(months,product_A_sales, label="Product A")
    ax.set_title('Penjualan Produk A per Bulan')
    ax.set_xlabel('Bulan')
    ax.set_ylabel('Penjualan')
    st.pyplot(fig)

# mutiple line plot & customizations
def mutiple_plot():
    fig, ax = plt.subplots()
    ax.plot(months,product_A_sales, label="Product A", color='blue', linestyle='--',marker='o')
    ax.plot(months,product_B_sales, label="Product B", color='red',linestyle='-',marker='x')
    ax.set_title('Penjualan Produk A per Bulan')
    ax.set_xlabel('Bulan')
    ax.set_ylabel('Penjualan')
    st.pyplot(fig)
#data sample tambahan
product_C_sales = [18,2,25,28,32,38,42,48,52,56,60, 65]
product_D_sales = [7,9,11,13,16,18,20,23,25,28,30,33]

def tren_line():
     fig, axs = plt.subplots()
     axs.plot(months,product_C_sales, label="Product C", color='green', linestyle=':')
     axs.plot(months,product_D_sales, label="Product D", color='purple',linestyle='--')
     axs.set_title('Penjualan Produk A per Bulan')
     axs.set_xlabel('Bulan')
     axs.set_ylabel('Penjualan')
     axs.legend()
     axs.grid(True)
     st.pyplot(fig)

def subplots():
    fig, axs = plt.subplots(2, 1, figsize=(10,8))
    axs[0].plot(months, product_C_sales, label='Product C', color='green', marker='d')
    axs[0].set_title('Penjualan Produk per Bulan')
    axs[0].set_xlabel('Bulan')
    axs[0].set_ylabel('Jumlah Penjualan')
    axs[0].legend()
    axs[0].grid('True')


    #plot pertama untuk produk D
    axs[1].plot(months, product_D_sales, label='Product D', color='black', marker='s')
    axs[1].set_title('Penjualan Produk per Bulan')
    axs[1].set_xlabel('Bulan')
    axs[1].set_ylabel('Jumlah Penjualan')
    axs[1].legend()
    axs[1].grid('True')

    plt.tight_layout()
    st.pyplot(fig)
#logika untuk menampilkan visual
if option == "Single Line Plot":
    line_plot()
elif option == "Mutiple & Customizations":
    mutiple_plot()
elif option == 'Jenis Garis untuk Menunjukan Tren':
    tren_line()
elif option == "Subplot":
    subplots()

