# Music Sales data analysis

Français | English

## French description  

Ce projet est un exemple d'analyse de données de ventes de musique. Il utilise un DataFrame pandas pour stocker les informations sur les ventes de différents albums, puis effectue des opérations de nettoyage et de transformation des données en vue de la réalisation d'un dashboard.

L'objectif du projet est de montrer un pipeline data simple de bout en bout :  
- collecte des données
- nettoyage et transformation avec Python
- export des données au format CSV
- utilisation des données dans un dashboard Power BI

Il s'agit également de mon premier projet sur Power BI, réalisé pour découvrir l'outil et apprendre à construire une visualisation claire à partir de données préparées en amont.

### Pipeline data

**1. Collecte**  
Les données de ventes sont rassemblées dans un format tabulaire exploitable pour l'analyse.

**2. Nettoyage et transformation**  
Le script Python permet de :
- organiser les données dans un DataFrame ;
- vérifier et préparer les informations utiles ;
- transformer les données pour faciliter leur utilisation dans Power BI.

**3. Export**  
Les données nettoyées sont exportées dans un fichier CSV :  
`music_sales.csv`

Ce fichier sert ensuite de source de données pour la visualisation.

**4. Visualisation**  
Le dashboard Power BI permet d'explorer les données à travers plusieurs vues :
- cartes de synthèse ;
- courbe de progression cumulée ;
- histogrammes par artiste et par produit.


### Informations techniques

Librairies utilisées :
- pandas  

Data visualization :
- Power BI  

**Organisation du projet :**
- main.py : script principal pour la création et le nettoyage du DataFrame
- powerbi/music_sales_dashboard.pbix : fichier Power BI pour la visualisation des données
- music_sales.csv : fichier CSV contenant les données de ventes nettoyées
- requirements.txt : fichier listant les dépendances du projet


### Aperçu du dashboard

![Dashboard](powerbi/dashboard.png)

Le dashboard présente plusieurs indicateurs :

- **Sum of Sales** : total des ventes 
- **Average Sale** : valeur moyenne d'une vente 
- **Cumulative Product Sales** : évolution cumulée des ventes dans le temps 
- **Sales by Artist** : comparaison des ventes par artiste 
- **Sales by Product** : comparaison des ventes par produit


## English description

This project is an example of music sales data analysis. It uses a pandas DataFrame to store data about sales of different albums, then cleans and transforms the data to use it in a dashboard. 

The goal of the project is to show a simple end-to-end data pipeline:
- data collection
- cleaning and transformation with Python
- exporting data to CSV format
- using the data in a Power BI dashboard

It is also m y first Power Bi project, created to explore the tool and learn how to build clear data vizualizations from pre-processed data.

### Data pipeline

**1. Collection**
The sales data are gathered in a tabular format that can be used for the analysis.

**2. Cleaning and transformation**
The Python script allows to:
- organize the data in a DataFrame
- check and prepare useful information
- transform the data to enable its use in Power BI

**3. Export**
The cleaned data are exported to a CSV file: 
`music_sales.csv`

This file will then be used as the data source for the vizualization.

**4. Visualization**
The PowerBI dashboard allow to explore the data through several views:
- summary cards
- cumulative sales graph
- histograms by artist and by product

### Technical information

Libraries used:
- pandas

Data visualization:
- Power BI

**Project structure:**
- main.py : main script to create and clean the DataFrame
- powerbi/music_sales_dashboard.pbix : Power BI file for data visualization
- music_sales.csv : CSV file containing the cleaned sales data
- requirements.txt : file listing the project dependencies

### Dashboard overview

![Dashboard](powerbi/dashboard.png)

The dashboard presents several indicators:

- **Sum of Sales** : total sales
- **Average Sale** : average value of a sale
- **Cumulative Product Sales** : cumulative sales over time
- **Sales by Artist** : comparison of sales by artist
- **Sales by Product** : comparison of sales by product
