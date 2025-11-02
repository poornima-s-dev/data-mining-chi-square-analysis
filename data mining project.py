#!/usr/bin/env python
# coding: utf-8

# In[15]:


import pandas as pd
data=pd.read_csv(r"C:\Users\poorn\Downloads\sareeData2.csv")


# In[16]:


# Remove rows with any missing values
data.dropna(inplace=True)

# Remove columns with any missing values
data.dropna(axis=1, inplace=True)
print(data)


# In[9]:


from scipy.stats import chi2_contingency
def Degree_of_freedom():
        r,c=2,2
        return(r-1)*(c-1)
data=pd.DataFrame ([[350,450,800],[695,750,1445],[490,600,1090],[625,800,1425],[650,750,1400],[850,900,1750],[1150,1350,2500],[875,900,1775],[625,800,1425],[1225,1500,2725],[495,560,1055],[975,1000,1975],[350,500,850],[650,700,1350],[595,650,1245],[395,500,895],[1595,2000,3595],[495,560,1055],[1075,1120,2195],[1020,1300,2320],[2000,2200,4200],[6850,7000,13850],[8450,8600,17050],[7450,7550,15000],[9900,10000,19900],[2000,2200,4200],[2220,2250,4470],[3150,3250,6400],[1100,1200,2300],[1300,1250,2550],[2300,2500,4800],[1000,1500,2500],[2200,2500,4700],[3000,3100,6100],[900,950,1850],[1200,1300,2500],[7335,7550,14885],[6000,6100,12100],[4500,5000,9500],[900,950,1850],[1899,2000,3899],[3100,3120,6220],[1106,1250,2356],[998,1000,1998],[800,850,1650],[6140,6500,12640],[590,600,1190],[700,750,1450],[1100,1500,2600],[850,900,1750],[500,650,1150],[600,690,1290],[1250,1500,2750],[4000,4350,8350],[750,870,1620],[400,500,900],[690,750,1440],[900,1000,1900],[2060,2399,4459],[7000,7199,14199],[860,960,1820],[570,690,1260],[4600,5000,9600],[550,620,1170],[680,800,1480],[500,700,1200],[1600,1850,3450],[5050,6000,11050],[650,800,1450],[790,900,1690],[500,590,1090],[250,400,650],[300,460,760],[540,620,1160],[1500,1999,3499],[290,400,690],[760,900,1660],[800,1000,1800],[2860,3000,5860],[680,850,1530],[750,900,1650],[800,999,1799],[6080,6999,13079],[3500,4000,7500],[480,550,1030],[500,650,1150],[380,460,840],[860,1000,1860],[2400,2650,5050],[1800,1999,3799],[900,1200,2100],[670,800,1470],[1700,1880,3580],[7899,8099,15998],[700,890,1590],[480,600,1080],[790,999,1789],[640,900,1540],[1900,2200,4100],[3000,3200,6200],[1200,1400,2600],[1240,1440,2680],[1590,1790,3380],[1600,1800,3400],[2300,2500,4800],[4300,4500,8800],[7800,8000,15800],[5000,5200,10200],[4500,4800,9300],[5400,5600,11000],[3400,3600,7000],[6700,6900,13600],[8700,8900,17600],[4800,5000,9800],[5900,6000,11900],[6900,7000,13900],[7900,8000,15900],[8900,9000,17900],[3900,4500,8400],[2800,4600,7400],[1200,3000,4200],[3000,5000,8000],[900,300,2200],[3700,4000,7700],[5700,6000,11700],[7500,8000,15500],[8400,9000,17400],[9500,10000,19500],[1000,2000,3000],[2000,3000,5000],[3000,4000,7000],[4000,500,9000],[5300,6000,11300],[4200,5000,9200],[5700,6000,11700],[8600,9000,17600],[9800,10000,19800],[11000,12000,23000],[3200,4000,7200],[4500,5000,9500],[7900,8000,15900],[5800,6000,11800],[2700,3000,5700],[2880,3000,5880],[1300,2000,3300],[2800,3000,5800],[3400,4000,7400],[3100,4000,7100],[3900,4000,7900],[6700,7000,13700],[4500,5000,9500],[6500,7000,13500],[7800,8900,16700],[9600,12000,21600],[9300,10500,19800],[9400,9900,19300],[2800,4500,7300],[4700,5000,9700],[6900,7200,14100],[4100,5200,9300],[6200,7300,13500],[8400,9200,17600],[9600,10300,19900],[4700,5500,10200],[8000,8900,16900],[3000,3400,6400],[2000,4000,6000],[5900,6000,11900],[1900,2300,4200],[3900,4200,8100],[2800,3100,5900],[3600,4250,7850],[4800,5500,10300],[5900,6050,11950],[6900,7150,14050],[7900,8000,15900],[4700,5300,10000],[3900,4200,8100],[2900,3400,6300],[1400,1500,2900],[1900,2300,4200],[800,1200,2000],[600,700,1300],[400,590,990],[6700,6180,12880],[950,1700,2650],[550,600,1150],[6700,6700,13400],[4800,4900,9700],[2700,3400,6100],[3900,4600,8500],[2600,3200,5800],[3400,4500,7900],[7800,8300,16100],[2300,4500,6800],[4600,5700,10300],[8900,9300,18200]], 
                index = ['Ciffon','Karishma cotton','Mysore silk','Metro chiffon','Meenavjala','Jagori','Mi soft queen','Rich Feel','Ajmera','Ridham Silk','Renna','Kaira','Lilen silk','Kaveri','Fancy saree','Cotton Boota','Crystal Jute','Aakansha', 'Nalkusha','Bansari silk', 'Saanjh','Kanisha purple','Aima green','Shanaya','Chanderi','Assam','Kanchipuram','Art silk','Baluchari','Katan','Kashmiri','Tussar','Bomkai','Gadwal','Maheshwari','Raw silk','Champa','Paithani','Sambalpuri','Darmavaram','Patola','Organza','Pochambally','Double Ikat','Kota silk','Konrad','Matka','Narayanpet','Tanchoi','Uppada','Khadi sarees','Kovai Cora','Ganga Jamuna Saree','Kota Doria','Venkatagiri','Sambalpuri','Gadwal Saree','Kantha Saree','Mysore Cotton Saree','Bhagalpuri Silk Sarees','Banarasi Silk','Kanjeevaram Silk','Kasavu Saree','Paithani Silk','Bandhani Saree','Chanderi','Muga Silk','Leheriya Saree','Pochampally','Baluchari Silk','Phulkari Saree','Chikankari ','Patola Saree','Kalamkari','Bomkai','Kovai Cora','Jamdani Cotton Saree','Kalamkari Cotton Saree','Tant Cotton Saree','Gadwal Cotton Saree','Venkatagiri Cotton Saree','Mangalagiri Cotton Saree','Madurai Cotton Saree','Sambalpuri Cotton Saree','Baluchari Cotton Saree','Bomkai ','Kasavu','Kora Silk Saree','Net Saree','work saree','Georgette Saree','Kerala Kasavu Saree','Assam Silk Saree','Banarasi Saree','Chanderi Saree','Bandhani Saree','Paithani Saree','Chikankari Saree','Chikankari Saree','Ciffon','Karishma cotton','Mysore silk','Cadoury','Metro chiffon','Meenavjala','Jagori','Mi soft queen','Rich Feel','Ajmera','Ridham Silk','Renna','Kaira','Lilen silk','Kaveri','Fancy saree','Cotton Boota','Crystal Jute','Aakansha','Nalkusha','Bansari silk', 'Saanjh','Kanisha purple','Aima green','Shanaya','Chanderi','Assam','Kanchipuram','Art silk','Baluchari','Katan','Kashmiri','Tussar','Bomkai','Gadwal','Maheshwari','Raw silk','Champa','Paithani','Sambalpuri','Darmavaram','Patola','Organza','Pochambally','Double Ikat','Kota silk','Konrad','Matka','Narayanpet','Tanchoi','Uppada',' Khadi sarees',' Kovai Cora','Ganga Jamuna Saree','Kota Doria','Venkatagiri','Sambalpuri','Gadwal Saree','Kantha Saree','Mysore Cotton Saree','Bhagalpuri Silk Sarees','Banarasi Silk','Kanjeevaram Silk','Kasavu Saree','Paithani Silk','Bandhani Saree','Chanderi','Muga Silk','Leheriya Saree','Pochampally','Baluchari Silk','Phulkari Saree','Chikankari ','Patola Saree ','Kalamkari','Bomkai','Kovai Cora','Jamdani Cotton Saree','Kalamkari Cotton Saree','Tant Cotton Saree','Gadwal Cotton Saree','Venkatagiri Cotton Saree','Mangalagiri Cotton Saree','Madurai Cotton Saree','Sambalpuri Cotton Saree','Baluchari Cotton Saree','Bomkai ','Kasavu','Kora Silk Saree','Net Saree','work saree','Georgette Saree','Kerala Kasavu Saree','Assam Silk Saree','Banarasi Saree','Chanderi Saree','Bandhani Saree','Paithani Saree'],
                columns = ['Actual Price', 'Sale Price', 'Total'])

d1=Degree_of_freedom()
print('Degree of freedom',d1)


# In[10]:


df=chi2_contingency (data) [3]
print(df)
# these are predicted data for the actual data in dataset


# In[11]:


print('Chi square value=', chi2_contingency(data)[0]) 

#formula X2=sum(Oi-Ei)2/Ei


# In[3]:


table_val=10.828
# We Compare chi square value and table value for whether it is strongly corelated or weakly corelated
if(chi2_contingency (data)[0]>table_val):
    print("Strongly correlated")
else:
    print("Weakly correlated")


# In[16]:


import matplotlib.pyplot as plt

# Actual and predicted saree prices

actul_prices=[350,450,800,695,750,1445,490,600,1090,625]
#800,1425],[650,750,1400],[850,900,1750],[1150,1350,2500],[875,900,1775],[625,800,1425],[1225,1500,2725],[495,560,1055],[975,1000,1975],[350,500,850],[650,700,1350],[595,650,1245],[395,500,895],[1595,2000,3595],[495,560,1055],[1075,1120,2195],[1020,1300,2320],[2000,2200,4200],[6850,7000,13850],[8450,8600,17050],[7450,7550,15000],[9900,10000,19900],[2000,2200,4200],[2220,2250,4470],[3150,3250,6400],[1100,1200,2300],[1300,1250,2550],[2300,2500,4800],[1000,1500,2500],[2200,2500,4700],[3000,3100,6100],[900,950,1850],[1200,1300,2500],[7335,7550,14885],[6000,6100,12100],[4500,5000,9500],[900,950,1850],[1899,2000,3899],[3100,3120,6220],[1106,1250,2356],[998,1000,1998],[800,850,1650],[6140,6500,12640],[590,600,1190],[700,750,1450],[1100,1500,2600],[850,900,1750],[500,650,1150],[600,690,1290],[1250,1500,2750],[4000,4350,8350],[750,870,1620],[400,500,900],[690,750,1440],[900,1000,1900],[2060,2399,4459],[7000,7199,14199],[860,960,1820],[570,690,1260],[4600,5000,9600],[550,620,1170],[680,800,1480],[500,700,1200],[1600,1850,3450],[5050,6000,11050],[650,800,1450],[790,900,1690],[500,590,1090],[250,400,650],[300,460,760],[540,620,1160],[1500,1999,3499],[290,400,690],[760,900,1660],[800,1000,1800],[2860,3000,5860],[680,850,1530],[750,900,1650],[800,999,1799],[6080,6999,13079],[3500,4000,7500],[480,550,1030],[500,650,1150],[380,460,840],[860,1000,1860],[2400,2650,5050],[1800,1999,3799],[900,1200,2100],[670,800,1470],[1700,1880,3580],[7899,8099,15998],[700,890,1590],[480,600,1080],[790,999,1789],[640,900,1540],[1900,2200,4100],[3000,3200,6200],[1200,1400,2600],[1240,1440,2680],[1590,1790,3380],[1600,1800,3400],[2300,2500,4800],[4300,4500,8800],[7800,8000,15800],[5000,5200,10200],[4500,4800,9300],[5400,5600,11000],[3400,3600,7000],[6700,6900,13600],[8700,8900,17600],[4800,5000,9800],[5900,6000,11900],[6900,7000,13900],[7900,8000,15900],[8900,9000,17900],[3900,4500,8400],[2800,4600,7400],[1200,3000,4200],[3000,5000,8000],[900,300,2200],[3700,4000,7700],[5700,6000,11700],[7500,8000,15500],[8400,9000,17400],[9500,10000,19500],[1000,2000,3000],[2000,3000,5000],[3000,4000,7000],[4000,500,9000],[5300,6000,11300],[4200,5000,9200],[5700,6000,11700],[8600,9000,17600],[9800,10000,19800],[11000,12000,23000],[3200,4000,7200],[4500,5000,9500],[7900,8000,15900],[5800,6000,11800],[2700,3000,5700],[2880,3000,5880],[1300,2000,3300],[2800,3000,5800],[3400,4000,7400],[3100,4000,7100],[3900,4000,7900],[6700,7000,13700],[4500,5000,9500],[6500,7000,13500],[7800,8900,16700],[9600,12000,21600],[9300,10500,19800],[9400,9900,19300],[2800,4500,7300],[4700,5000,9700],[6900,7200,14100],[4100,5200,9300],[6200,7300,13500],[8400,9200,17600],[9600,10300,19900],[4700,5500,10200],[8000,8900,16900],[3000,3400,6400],[2000,4000,6000],[5900,6000,11900],[1900,2300,4200],[3900,4200,8100],[2800,3100,5900],[3600,4250,7850],[4800,5500,10300],[5900,6050,11950],[6900,7150,14050],[7900,8000,15900],[4700,5300,10000],[3900,4200,8100],[2900,3400,6300],[1400,1500,2900],[1900,2300,4200],[800,1200,2000],[600,700,1300],[400,590,990],[6700,6180,12880],[950,1700,2650],[550,600,1150],[6700,6700,13400],[4800,4900,9700],[2700,3400,6100],[3900,4600,8500],[2600,3200,5800],[3400,4500,7900],[7800,8300,16100],[2300,4500,6800],[4600,5700,10300],[8900,9300,18200]] 
#[350, 695, 490, 625, 650, 850, 1150, 875, 625, 1225]
                 #495, 975, 350, 650, 595, 395, 1595, 495, 1075, 1020, 2000, 6850, 8450, 7450, 9900, 2000, 2220, 3150, 1100, 1300, 2300, 1000, 2200, 3000, 900, 1200, 7335, 6000, 4500, 900, 1899, 3100, 1106, 998, 800, 6140, 590, 700, 1100, 850, 500, 600, 1250, 4000, 750, 400, 690, 900, 2060, 7000, 860, 570, 4600, 550, 680, 500, 1600, 5050, 650, 790, 500, 250, 300, 540, 1500, 290, 760, 800, 2860, 680, 750, 800, 6080, 3500, 480, 500, 380, 860, 2400, 1800, 900, 850, 670, 1700, 7899, 700, 480, 790, 640, 1900, 3000, 1200, 1240, 1590, 1600, 2300, 4300, 7800, 5000, 4500, 5400, 3400, 6700, 8700, 4800, 5900, 6900, 7900, 8900, 3900, 2800, 1200, 3000, 900, 3700, 5700, 7500, 8400, 9500, 1000, 2000, 3000, 4000, 5300, 4200, 5700, 8600, 9800, 11000, 3200, 4500, 7900, 5800, 2700, 2880, 1300, 2800, 3400, 3100, 3900, 6700, 4500, 6500, 7800, 9600, 9300, 9400, 2800, 4700, 6900, 4100, 6200, 8400, 9600, 4700, 8000, 3000, 2000, 5900, 1900, 3900, 2800, 3600, 4800, 5900, 6900, 7900, 4700, 3900, 2900, 1400, 1900, 800, 600, 400, 6700, 950, 550, 6700, 4800, 2700, 3900, 2600, 3400, 7800, 2300, 4600, 8900]


predicted_prices=[ 379,418,801,686,756,1447,517,570,1092,676]


#[450, 750, 600, 800, 750, 900, 1350, 900, 800, 1500]
                    #560, 1000, 500, 700, 650, 500, 2000, 560, 1120, 1300, 2200, 7000, 8600, 7550, 10000, 2200, 2250, 3250, 1200, 1250, 2500, 1500, 2500, 3100, 950, 1300, 7550, 6100, 5000, 950, 2000, 3120, 1250, 1000, 850, 6500, 600, 750, 1500, 900, 650, 690, 1500, 4350, 870, 500, 750, 1000, 2399, 7199, 960, 690, 5000, 620, 800, 700, 1850, 6000, 800, 900, 590, 400, 460, 620, 1999, 400, 900, 1000, 3000, 850, 900, 999, 6999, 4000, 550, 650, 460, 1000, 2650, 1999, 1200, 970, 800, 1880, 8099, 890, 600, 999, 900, 2200, 3200, 1400, 1440, 1790, 1800, 2500, 4500, 8000, 5200, 4800, 5600, 3600, 6900, 8900, 5000, 6000, 7000, 8000, 9000, 4500, 4600, 3000, 5000, 1300, 4000, 6000, 8000, 9000, 10000, 2000, 3000, 4000, 5000, 6000, 5000, 6000, 9000, 10000, 12000, 4000, 5000, 8000, 6000, 3000, 3000, 2000, 3000, 4000, 4000, 4000, 7000, 5000, 7000, 8900, 12000, 10500, 9900, 4500, 5000, 7200, 5200, 7300, 9200, 10300, 5500, 8900, 3400, 4000, 6000, 2300, 4200, 3100, 4250, 5500, 6050, 7150, 8000, 5300, 4200, 3400, 1500, 2300, 1200, 700, 590, 6180, 1700, 600, 6700, 4900, 3400, 4600, 3200, 4500, 8300, 4500, 5700, 9300]

# Calculate accuracy for each prediction
accuracies = []
for actual, predicted in zip(actual_prices, predicted_prices):
    accuracy = 1 - abs(actual - predicted) / actual
    accuracies.append(accuracy)

# Plot accuracy over time as a bar chart
plt.bar(range(1, len(actual_prices) + 1), accuracies)
plt.title('Accuracy of Saree Price Predictions')
plt.xlabel('Time (Days)')
plt.ylabel('Accuracy')
plt.xticks(range(1, len(actual_prices) + 1))
plt.ylim(0, 1)
plt.grid(axis='y')
plt.show()


# In[15]:


import matplotlib.pyplot as plt

# Actual and predicted saree prices
actual_prices = [350, 695, 490, 625, 650, 850, 1150, 875, 625, 1225]
                 #495, 975, 350, 650, 595, 395, 1595, 495, 1075, 1020, 2000, 6850, 8450, 7450, 9900, 2000, 2220, 3150, 1100, 1300, 2300, 1000, 2200, 3000, 900, 1200, 7335, 6000, 4500, 900, 1899, 3100, 1106, 998, 800, 6140, 590, 700, 1100, 850, 500, 600, 1250, 4000, 750, 400, 690, 900, 2060, 7000, 860, 570, 4600, 550, 680, 500, 1600, 5050, 650, 790, 500, 250, 300, 540, 1500, 290, 760, 800, 2860, 680, 750, 800, 6080, 3500, 480, 500, 380, 860, 2400, 1800, 900, 850, 670, 1700, 7899, 700, 480, 790, 640, 1900, 3000, 1200, 1240, 1590, 1600, 2300, 4300, 7800, 5000, 4500, 5400, 3400, 6700, 8700, 4800, 5900, 6900, 7900, 8900, 3900, 2800, 1200, 3000, 900, 3700, 5700, 7500, 8400, 9500, 1000, 2000, 3000, 4000, 5300, 4200, 5700, 8600, 9800, 11000, 3200, 4500, 7900, 5800, 2700, 2880, 1300, 2800, 3400, 3100, 3900, 6700, 4500, 6500, 7800, 9600, 9300, 9400, 2800, 4700, 6900, 4100, 6200, 8400, 9600, 4700, 8000, 3000, 2000, 5900, 1900, 3900, 2800, 3600, 4800, 5900, 6900, 7900, 4700, 3900, 2900, 1400, 1900, 800, 600, 400, 6700, 950, 550, 6700, 4800, 2700, 3900, 2600, 3400, 7800, 2300, 4600, 8900]

predicted_prices =[ 379,418,801,686,756,1447,517,570,1092,676]
#560, 1000, 500, 700, 650, 500, 2000, 560, 1120, 1300, 2200, 7000, 8600, 7550, 10000, 2200, 2250, 3250, 1200, 1250, 2500, 1500, 2500, 3100, 950, 1300, 7550, 6100, 5000, 950, 2000, 3120, 1250, 1000, 850, 6500, 600, 750, 1500, 900, 650, 690, 1500, 4350, 870, 500, 750, 1000, 2399, 7199, 960, 690, 5000, 620, 800, 700, 1850, 6000, 800, 900, 590, 400, 460, 620, 1999, 400, 900, 1000, 3000, 850, 900, 999, 6999, 4000, 550, 650, 460, 1000, 2650, 1999, 1200, 970, 800, 1880, 8099, 890, 600, 999, 900, 2200, 3200, 1400, 1440, 1790, 1800, 2500, 4500, 8000, 5200, 4800, 5600, 3600, 6900, 8900, 5000, 6000, 7000, 8000, 9000, 4500, 4600, 3000, 5000, 1300, 4000, 6000, 8000, 9000, 10000, 2000, 3000, 4000, 5000, 6000, 5000, 6000, 9000, 10000, 12000, 4000, 5000, 8000, 6000, 3000, 3000, 2000, 3000, 4000, 4000, 4000, 7000, 5000, 7000, 8900, 12000, 10500, 9900, 4500, 5000, 7200, 5200, 7300, 9200, 10300, 5500, 8900, 3400, 4000, 6000, 2300, 4200, 3100, 4250, 5500, 6050, 7150, 8000, 5300, 4200, 3400, 1500, 2300, 1200, 700, 590, 6180, 1700, 600, 6700, 4900, 3400, 4600, 3200, 4500, 8300, 4500, 5700, 9300]

# Calculate accuracy for each prediction
accuracies = []
for actual, predicted in zip(actual_prices, predicted_prices):
    accuracy = 1 - abs(actual - predicted) / actual
    accuracies.append(accuracy)

# Calculate error rates
error_rates = [1 - accuracy for accuracy in accuracies]

# Plot error rates over time as a bar chart
plt.bar(range(1, len(actual_prices) + 1), error_rates, color='red')
plt.title('Error Rate of Saree Price Predictions')
plt.xlabel('Time (Days)')
plt.ylabel('Error Rate')
plt.xticks(range(1, len(actual_prices) + 1))
plt.grid(axis='y')
plt.show()


# In[17]:


import matplotlib.pyplot as plt

# Actual and predicted saree prices
actual_prices = [350, 695, 490, 625, 650, 850, 1150, 875, 625, 1225]
                #495, 975, 350, 650, 595, 395, 1595, 495, 1075, 1020, 2000, 6850, 8450, 7450, 9900, 2000, 2220, 3150, 1100, 1300, 2300, 1000, 2200, 3000, 900, 1200, 7335, 6000, 4500, 900, 1899, 3100, 1106, 998, 800, 6140, 590, 700, 1100, 850, 500, 600, 1250, 4000, 750, 400, 690, 900, 2060, 7000, 860, 570, 4600, 550, 680, 500, 1600, 5050, 650, 790, 500, 250, 300, 540, 1500, 290, 760, 800, 2860, 680, 750, 800, 6080, 3500, 480, 500, 380, 860, 2400, 1800, 900, 850, 670, 1700, 7899, 700, 480, 790, 640, 1900, 3000, 1200, 1240, 1590, 1600, 2300, 4300, 7800, 5000, 4500, 5400, 3400, 6700, 8700, 4800, 5900, 6900, 7900, 8900, 3900, 2800, 1200, 3000, 900, 3700, 5700, 7500, 8400, 9500, 1000, 2000, 3000, 4000, 5300, 4200, 5700, 8600, 9800, 11000, 3200, 4500, 7900, 5800, 2700, 2880, 1300, 2800, 3400, 3100, 3900, 6700, 4500, 6500, 7800, 9600, 9300, 9400, 2800, 4700, 6900, 4100, 6200, 8400, 9600, 4700, 8000, 3000, 2000, 5900, 1900, 3900, 2800, 3600, 4800, 5900, 6900, 7900, 4700, 3900, 2900, 1400, 1900, 800, 600, 400, 6700, 950, 550, 6700, 4800, 2700, 3900, 2600, 3400, 7800, 2300, 4600, 8900]
#pedicted prices
predicted_prices = [ 379,418,801,686,756,1447,517,570,1092,676]
                    #560, 1000, 500, 700, 650, 500, 2000, 560, 1120, 1300, 2200, 7000, 8600, 7550, 10000, 2200, 2250, 3250, 1200, 1250, 2500, 1500, 2500, 3100, 950, 1300, 7550, 6100, 5000, 950, 2000, 3120, 1250, 1000, 850, 6500, 600, 750, 1500, 900, 650, 690, 1500, 4350, 870, 500, 750, 1000, 2399, 7199, 960, 690, 5000, 620, 800, 700, 1850, 6000, 800, 900, 590, 400, 460, 620, 1999, 400, 900, 1000, 3000, 850, 900, 999, 6999, 4000, 550, 650, 460, 1000, 2650, 1999, 1200, 970, 800, 1880, 8099, 890, 600, 999, 900, 2200, 3200, 1400, 1440, 1790, 1800, 2500, 4500, 8000, 5200, 4800, 5600, 3600, 6900, 8900, 5000, 6000, 7000, 8000, 9000, 4500, 4600, 3000, 5000, 1300, 4000, 6000, 8000, 9000, 10000, 2000, 3000, 4000, 5000, 6000, 5000, 6000, 9000, 10000, 12000, 4000, 5000, 8000, 6000, 3000, 3000, 2000, 3000, 4000, 4000, 4000, 7000, 5000, 7000, 8900, 12000, 10500, 9900, 4500, 5000, 7200, 5200, 7300, 9200, 10300, 5500, 8900, 3400, 4000, 6000, 2300, 4200, 3100, 4250, 5500, 6050, 7150, 8000, 5300, 4200, 3400, 1500, 2300, 1200, 700, 590, 6180, 1700, 600, 6700, 4900, 3400, 4600, 3200, 4500, 8300, 4500, 5700, 9300]

# Calculate accuracy and error rate for each pair of prediction
#This loop calculates the accuracy and error rate for each prediction pairs and appends them to separate lists.
accuracies = []
error_rates = []
for actual, predicted in zip(actual_prices, predicted_prices):
    accuracy = 1 - abs(actual - predicted) / actual
    error_rate = 1 - accuracy
    accuracies.append(accuracy)q
    error_rates.append(error_rate)

# Plot accuracy and error rate over time as a bar chart
fig, ax = plt.subplots()

bar_width = 0.35
index = range(1, len(actual_prices) + 1)

bar1 = ax.bar(index, accuracies, bar_width, label='Accuracy')
bar2 = ax.bar([i + bar_width for i in index], error_rates, bar_width, label='Error Rate', color='red')

ax.set_xlabel('Time (Days)')
ax.set_ylabel('Scores')
ax.set_title('Accuracy and Error Rate of Saree Price Predictions')
ax.set_xticks([i + bar_width / 2 for i in index])
ax.set_xticklabels(index)
ax.legend()

plt.show()
# This graph represents that accuracy and error rate of each pair of actual data and predicted data 


# In[18]:


import numpy as np
import scipy.stats

# Calculate Pearson correlation coefficient between actual prices and accuracies
actual_prices = [350, 695, 490, 625, 650, 850, 1150, 875, 625, 1225]
predicted_prices = [ 379,418,801,686,756,1447,517,570,1092,676]
accuracies = []
error_rates = []
for actual, predicted in zip(actual_prices, predicted_prices):
    accuracy = 1 - abs(actual - predicted) / actual
    error_rate = 1 - accuracy
    accuracies.append(accuracy)
    error_rates.append(error_rate)
pearson_corr_actual_accuracy = np.corrcoef(actual_prices, accuracies)[0, 1]
print("Pearson correlation between actual prices and accuracies:", pearson_corr_actual_accuracy)

# Calculate Pearson correlation coefficient between actual prices and error rates
pearson_corr_actual_error = np.corrcoef(actual_prices, error_rates)[0, 1]
print("Pearson correlation between actual prices and error rates:", pearson_corr_actual_error)

# Calculate Pearson correlation coefficient between predicted prices and accuracies
pearson_corr_predicted_accuracy = np.corrcoef(predicted_prices, accuracies)[0, 1]
print("Pearson correlation between predicted prices and accuracies:", pearson_corr_predicted_accuracy)

# Calculate Pearson correlation coefficient between predicted prices and error rates
pearson_corr_predicted_error = np.corrcoef(predicted_prices, error_rates)[0, 1]
print("Pearson correlation between predicted prices and error rates:", pearson_corr_predicted_error)

#These coefficients measure the linear relationship between the pairs of each variables.
#A coefficient close to 1 indicates a strong positive correlation, close to -1 indicates a strong negative correlation,
#close to 0 indicates no linear correlation.


# In[20]:


import numpy as np

# Define price ranges
price_bins = [0, 500, 1000, 1500, 2000, np.inf]
labels = ['0-500', '501-1000', '1001-1500', '1501-2000', '2001+']

# Discretize actual and predicted prices into bins
actual_bins = np.digitize(actual_prices, bins=price_bins)
predicted_bins = np.digitize(predicted_prices, bins=price_bins)

# Create confusion matrix
conf_matrix = np.zeros((len(labels), len(labels)), dtype=int)

# Fill confusion matrix
for actual_bin, predicted_bin in zip(actual_bins, predicted_bins):
    conf_matrix[actual_bin - 1, predicted_bin - 1] += 1

# Print confusion matrix
print("Confusion Matrix:")
print(conf_matrix)

# Print accuracy
total_samples = len(actual_prices)
correct_predictions = np.sum(np.diag(conf_matrix))
accuracy = correct_predictions / total_samples
print("Accuracy:", accuracy)


# In[21]:


import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Define price ranges with 500 intervals pairs
#We have taken bins for prices with different intervals
price_bins = [0, 500, 1000, 1500, 2000, np.inf]
labels = ['0-500', '501-1000', '1001-1500', '1501-2000', '2001+']

# Discretize actual and predicted prices into bins
actual_bins = np.digitize(actual_prices, bins=price_bins)
predicted_bins = np.digitize(predicted_prices, bins=price_bins)

# Create confusion matrix
conf_matrix = np.zeros((len(labels), len(labels)), dtype=int)

# Fill confusion matrix
for actual_bin, predicted_bin in zip(actual_bins, predicted_bins):
    conf_matrix[actual_bin - 1, predicted_bin - 1] += 1

# Plot confusion matrix as heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix, annot=True, cmap='Blues', fmt='d', xticklabels=labels, yticklabels=labels)
plt.xlabel('Predicted Price Range')
plt.ylabel('Actual Price Range')
plt.title('Confusion Matrix for Saree Price Predictions')
plt.show()

#Diagonal Cells (TP): These represent correct predictions. and it indicates (true positive)
#Off-diagonal Cells (FP and FN): These cells represent incorrect predictions.(False Positive) (False Negative).
#High value in diagonal cell represents accurate prediction 


# In[22]:


import matplotlib.pyplot as plt

# Plot actual prices vs predicted prices
plt.figure(figsize=(8, 6))
plt.scatter(actual_prices, predicted_prices, color='blue', alpha=0.5)
plt.plot([min(actual_prices), max(actual_prices)], [min(actual_prices), max(actual_prices)], color='red', linestyle='--')
plt.title('Actual vs Predicted Prices')
plt.xlabel('Actual Prices')
plt.ylabel('Predicted Prices')
plt.grid(True)
plt.show()


# In[ ]:




