/* Proiect Pachete Software - analiza eMAG
   Varianta simplificata pentru prezentare: 8 facilitati SAS clare. */

filename emagcsv "..\\data\\emag_orders.csv";

/* 1. Crearea unui set de date SAS dintr-un fisier extern CSV */
proc import datafile=emagcsv
    out=work.emag_raw
    dbms=csv
    replace;
    guessingrows=max;
run;

/* 2. Crearea si folosirea formatelor definite de utilizator */
proc format;
    value agegrp
        low - <25 = '18-24'
        25 - <35 = '25-34'
        35 - <45 = '35-44'
        45 - <55 = '45-54'
        55 - high = '55+';
    value returnfmt
        0 = 'Fara retur'
        1 = 'Cu retur';
run;

/* 3. Procesare conditionala a datelor si tratarea valorilor lipsa */
/* 4. Utilizarea functiilor SAS: missing(), month() */
data work.emag_clean;
    set work.emag_raw;
    format customer_age agegrp. returned returnfmt.;

    if missing(customer_age) then customer_age = 34;
    if missing(rating) then rating = 4.2;
    if missing(delivery_time_days) then delivery_time_days = 2.5;

    if order_value >= 4000 then sales_level = 'Ridicat';
    else if order_value >= 1500 then sales_level = 'Mediu';
    else sales_level = 'Scazut';

    order_month = month(order_date);
    net_value = order_value * (1 - returned * 0.15);
run;

/* 5. Crearea de subseturi de date */
data work.electronics work.other_categories;
    set work.emag_clean;
    if product_category in ('Telefoane', 'Laptopuri', 'TV', 'Gaming') then output work.electronics;
    else output work.other_categories;
run;

/* Set auxiliar pentru clasificarea oraselor */
data work.city_targets;
    length city $20 region_type $15;
    input city $ region_type $;
    datalines;
Bucuresti Capitala
Cluj-Napoca Regional
Iasi Regional
Timisoara Regional
Constanta Regional
Brasov Regional
Craiova Regional
Ploiesti Regional
Sibiu Regional
Oradea Regional
;
run;

/* 6. Combinarea seturilor de date prin PROC SQL */
proc sql;
    create table work.emag_joined as
    select a.*, b.region_type
    from work.emag_clean as a
    left join work.city_targets as b
    on a.city = b.city;
quit;

/* 7. Proceduri pentru raportare si statistici descriptive */
proc means data=work.emag_joined mean sum maxdec=2;
    class city product_category;
    var order_value net_value delivery_time_days rating;
run;

proc freq data=work.emag_joined;
    tables returned*delivery_type loyalty_tier*product_category / norow nocol nopercent;
run;

proc print data=work.electronics(obs=20) noobs;
    var order_id city product_category order_value sales_level returned rating;
    title "Primele 20 de comenzi din categoria electronice";
run;

/* 8. Generarea de grafice */
proc sgplot data=work.emag_joined;
    vbar product_category / response=order_value stat=sum;
    title "Vanzari totale pe categorii";
run;
