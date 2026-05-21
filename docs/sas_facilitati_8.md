# Partea SAS - 8 facilitati clare pentru prezentare

Organizatia analizata este eMAG, iar obiectivul economic este evaluarea activitatii comerciale pe baza comenzilor: vanzari, retururi, categorii de produse, orase si tipuri de livrare.

## 1. Crearea unui set de date SAS din fisier extern

Fisierul `emag_orders.csv` este importat in SAS cu `PROC IMPORT`.

Obiectiv economic: aducerea datelor despre comenzi intr-un format care poate fi analizat in SAS.

Variabile utilizate: `order_id`, `order_date`, `city`, `product_category`, `order_value`, `returned`, `rating`.

Explicatie: `PROC IMPORT` citeste fisierul CSV si creeaza setul temporar `work.emag_raw`.

## 2. Formate definite de utilizator

Sunt definite doua formate: unul pentru grupe de varsta si unul pentru retururi.

Obiectiv economic: afisarea mai clara a clientilor pe grupe de varsta si a comenzilor cu sau fara retur.

Variabile utilizate: `customer_age`, `returned`.

Explicatie: `PROC FORMAT` transforma valorile brute in etichete usor de citit, de exemplu `0 = Fara retur` si `1 = Cu retur`.

## 3. Procesare conditionala si tratarea valorilor lipsa

In pasul `DATA work.emag_clean`, valorile lipsa sunt inlocuite, iar comenzile sunt clasificate dupa valoare.

Obiectiv economic: pregatirea datelor pentru analiza si impartirea comenzilor in niveluri comerciale.

Variabile utilizate: `customer_age`, `rating`, `delivery_time_days`, `order_value`.

Explicatie: instructiunile `if`, `else if` si `else` creeaza variabila `sales_level`, cu valorile `Ridicat`, `Mediu` si `Scazut`.

## 4. Utilizarea functiilor SAS

Sunt folosite functiile `missing()` si `month()`.

Obiectiv economic: identificarea valorilor lipsa si extragerea lunii comenzii pentru analize lunare.

Variabile utilizate: `customer_age`, `rating`, `delivery_time_days`, `order_date`.

Explicatie: `missing()` verifica daca o variabila nu are valoare, iar `month(order_date)` extrage luna din data comenzii.

## 5. Crearea de subseturi de date

Setul de date este impartit in doua subseturi: `work.electronics` si `work.other_categories`.

Obiectiv economic: separarea produselor electronice de celelalte categorii pentru analiza diferentiata.

Variabile utilizate: `product_category`.

Explicatie: comenzile din categoriile `Telefoane`, `Laptopuri`, `TV` si `Gaming` sunt salvate in subsetul de electronice.

## 6. Combinarea seturilor de date prin PROC SQL

Setul principal de comenzi este combinat cu un set auxiliar care clasifica orasele.

Obiectiv economic: adaugarea tipului de regiune pentru analiza extinderii teritoriale.

Variabile utilizate: `city`, `region_type`.

Explicatie: `PROC SQL` foloseste un `left join` intre `work.emag_clean` si `work.city_targets`.

## 7. Proceduri pentru raportare si statistici descriptive

Sunt folosite `PROC MEANS`, `PROC FREQ` si `PROC PRINT`.

Obiectiv economic: obtinerea indicatorilor de vanzari, retururi si satisfactie pe orase si categorii.

Variabile utilizate: `order_value`, `net_value`, `delivery_time_days`, `rating`, `returned`, `delivery_type`, `loyalty_tier`.

Explicatie: `PROC MEANS` calculeaza medii si sume, `PROC FREQ` arata distributii de frecventa, iar `PROC PRINT` afiseaza un raport simplu cu primele comenzi din zona de electronice.

## 8. Generarea de grafice

Este folosit `PROC SGPLOT` pentru graficul vanzarilor totale pe categorii.

Obiectiv economic: identificarea vizuala a categoriilor care genereaza cele mai mari vanzari.

Variabile utilizate: `product_category`, `order_value`.

Explicatie: graficul de tip bara compara suma vanzarilor pentru fiecare categorie de produse.

## Concluzie economica

Partea SAS permite identificarea oraselor si categoriilor cu rezultate comerciale ridicate, observarea retururilor in functie de tipul de livrare si separarea produselor electronice de restul portofoliului. Rezultatele pot sustine decizii privind campaniile promotionale, logistica si extinderea pe orase regionale.
