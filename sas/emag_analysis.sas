/* Proiect Pachete Software - analiza eMAG */

filename emagcsv "..\\data\\emag_orders.csv";

proc import datafile=emagcsv
    out=work.emag_raw
    dbms=csv
    replace;
    guessingrows=max;
run;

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

data work.emag_clean;
    set work.emag_raw;
    format customer_age agegrp. returned returnfmt.;

    if missing(customer_age) then customer_age = 34;
    if missing(rating) then rating = 4.2;
    if missing(delivery_time_days) then delivery_time_days = 2.5;

    if order_value >= 4000 then sales_level = 'Ridicat';
    else if order_value >= 1500 then sales_level = 'Mediu';
    else sales_level = 'Scazut';

    net_value = order_value * (1 - returned * 0.15);
run;

data work.electronics work.other_categories;
    set work.emag_clean;
    if product_category in ('Telefoane', 'Laptopuri', 'TV', 'Gaming') then output work.electronics;
    else output work.other_categories;
run;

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

proc sql;
    create table work.emag_joined as
    select a.*, b.region_type
    from work.emag_clean as a
    left join work.city_targets as b
    on a.city = b.city;
quit;

data work.array_flags;
    set work.emag_joined;
    array indicators[3] discount_pct delivery_time_days rating;
    score_sum = 0;
    do i = 1 to dim(indicators);
        score_sum + indicators[i];
    end;
    drop i;
run;

proc means data=work.emag_joined mean sum maxdec=2;
    class city product_category;
    var order_value net_value delivery_time_days rating;
run;

proc freq data=work.emag_joined;
    tables returned*delivery_type loyalty_tier*product_category / norow nocol nopercent;
run;

proc report data=work.emag_joined nowd;
    columns city product_category order_value returned rating;
    define city / group;
    define product_category / group;
    define order_value / analysis mean;
    define returned / analysis n;
    define rating / analysis mean;
run;

proc sgplot data=work.emag_joined;
    vbar product_category / response=order_value stat=sum;
    title "Vanzari totale pe categorii";
run;

proc corr data=work.emag_joined;
    var order_value discount_pct delivery_time_days rating customer_age;
run;
