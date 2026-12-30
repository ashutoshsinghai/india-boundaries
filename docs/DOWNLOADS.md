# Downloads

Files made 2026-12-30. Every link points at the latest release.

All states together: Shapefile 1.49 GB, GeoJSON 1.07 GB, Parquet 1.21 GB. If you want the whole country, download bharatlas's all-India files instead: [direct links for every layer and format](../README.md#need-all-of-india-at-once).

## File names

```
boundaries-<LGD state code>-<state>-<format>.zip
```

The LGD state code is in the name so that a script can pick a state without guessing how its name is spelled.

## By script

```bash
# one state, one format
curl -LO https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-parquet.zip

# every state in one format (GitHub CLI)
gh release download --repo ashutoshsinghai/india-boundaries --pattern '*-parquet.zip'
```

## Every file

| State / UT | Code | Format | File | Size | SHA-256 |
|---|---:|---|---|---:|---|
| Andaman & Nicobar | 35 | Shapefile | [`boundaries-35-andaman-and-nicobar-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-35-andaman-and-nicobar-shp.zip) | 12.4 MB | `9e06447bda88b3fe…` |
| Andaman & Nicobar | 35 | GeoJSON | [`boundaries-35-andaman-and-nicobar-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-35-andaman-and-nicobar-geojson.zip) | 7.9 MB | `c0a5c66d60095b92…` |
| Andaman & Nicobar | 35 | Parquet | [`boundaries-35-andaman-and-nicobar-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-35-andaman-and-nicobar-parquet.zip) | 10.8 MB | `623bba662ea8aae7…` |
| Andhra Pradesh | 28 | Shapefile | [`boundaries-28-andhra-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-28-andhra-pradesh-shp.zip) | 55.4 MB | `763b5b95189c3ac8…` |
| Andhra Pradesh | 28 | GeoJSON | [`boundaries-28-andhra-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-28-andhra-pradesh-geojson.zip) | 40.6 MB | `e8016ef477a66e46…` |
| Andhra Pradesh | 28 | Parquet | [`boundaries-28-andhra-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-28-andhra-pradesh-parquet.zip) | 45.8 MB | `8931002014209bc7…` |
| Arunachal Pradesh | 12 | Shapefile | [`boundaries-12-arunachal-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-12-arunachal-pradesh-shp.zip) | 1.8 MB | `70ef8f8f20d1800a…` |
| Arunachal Pradesh | 12 | GeoJSON | [`boundaries-12-arunachal-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-12-arunachal-pradesh-geojson.zip) | 1.3 MB | `6c464d02148ca8ad…` |
| Arunachal Pradesh | 12 | Parquet | [`boundaries-12-arunachal-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-12-arunachal-pradesh-parquet.zip) | 1.8 MB | `526c3b46b1f5336a…` |
| Assam | 18 | Shapefile | [`boundaries-18-assam-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-shp.zip) | 30.2 MB | `40720354e29965e8…` |
| Assam | 18 | GeoJSON | [`boundaries-18-assam-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-geojson.zip) | 22.1 MB | `46aea3979a1d9205…` |
| Assam | 18 | Parquet | [`boundaries-18-assam-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-parquet.zip) | 25.8 MB | `fb971b6a35fcfc28…` |
| Bihar | 10 | Shapefile | [`boundaries-10-bihar-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-10-bihar-shp.zip) | 55.0 MB | `33a7b158f4e5af61…` |
| Bihar | 10 | GeoJSON | [`boundaries-10-bihar-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-10-bihar-geojson.zip) | 40.8 MB | `07aea56178e8b06f…` |
| Bihar | 10 | Parquet | [`boundaries-10-bihar-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-10-bihar-parquet.zip) | 46.7 MB | `072e0dafb35f5db6…` |
| Chandigarh | 4 | Shapefile | [`boundaries-04-chandigarh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-04-chandigarh-shp.zip) | 0.2 MB | `c15630c91a81117a…` |
| Chandigarh | 4 | GeoJSON | [`boundaries-04-chandigarh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-04-chandigarh-geojson.zip) | 0.1 MB | `585f96339ae6593e…` |
| Chandigarh | 4 | Parquet | [`boundaries-04-chandigarh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-04-chandigarh-parquet.zip) | 0.3 MB | `06764a7f96a1ec7f…` |
| Chhattisgarh | 22 | Shapefile | [`boundaries-22-chhattisgarh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-22-chhattisgarh-shp.zip) | 62.0 MB | `495821070fac2a05…` |
| Chhattisgarh | 22 | GeoJSON | [`boundaries-22-chhattisgarh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-22-chhattisgarh-geojson.zip) | 44.5 MB | `eb6f970b7adcc8b4…` |
| Chhattisgarh | 22 | Parquet | [`boundaries-22-chhattisgarh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-22-chhattisgarh-parquet.zip) | 50.5 MB | `09794fb487a0ceb4…` |
| Dadra, Nagar Haveli, Daman & Diu | 38 | Shapefile | [`boundaries-38-dadra-nagar-haveli-daman-and-diu-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-38-dadra-nagar-haveli-daman-and-diu-shp.zip) | 0.4 MB | `84590010a9deb56c…` |
| Dadra, Nagar Haveli, Daman & Diu | 38 | GeoJSON | [`boundaries-38-dadra-nagar-haveli-daman-and-diu-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-38-dadra-nagar-haveli-daman-and-diu-geojson.zip) | 0.3 MB | `3633316cc5fea9e7…` |
| Dadra, Nagar Haveli, Daman & Diu | 38 | Parquet | [`boundaries-38-dadra-nagar-haveli-daman-and-diu-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-38-dadra-nagar-haveli-daman-and-diu-parquet.zip) | 0.5 MB | `0410d34f4809db2c…` |
| Delhi | 7 | Shapefile | [`boundaries-07-delhi-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-07-delhi-shp.zip) | 7.1 MB | `c2bf6ad41488888e…` |
| Delhi | 7 | GeoJSON | [`boundaries-07-delhi-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-07-delhi-geojson.zip) | 4.9 MB | `af19ce81b3879b10…` |
| Delhi | 7 | Parquet | [`boundaries-07-delhi-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-07-delhi-parquet.zip) | 5.8 MB | `b5dafe928c91dae5…` |
| Goa | 30 | Shapefile | [`boundaries-30-goa-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-shp.zip) | 2.5 MB | `a94b0dfc722e910e…` |
| Goa | 30 | GeoJSON | [`boundaries-30-goa-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-geojson.zip) | 1.8 MB | `613161a6a43b73f3…` |
| Goa | 30 | Parquet | [`boundaries-30-goa-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-parquet.zip) | 2.4 MB | `e5773213f383eee5…` |
| Gujarat | 24 | Shapefile | [`boundaries-24-gujarat-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-24-gujarat-shp.zip) | 85.2 MB | `62660914196f268e…` |
| Gujarat | 24 | GeoJSON | [`boundaries-24-gujarat-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-24-gujarat-geojson.zip) | 60.7 MB | `926c116c70e4b4ee…` |
| Gujarat | 24 | Parquet | [`boundaries-24-gujarat-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-24-gujarat-parquet.zip) | 67.9 MB | `13f014a0d96c931e…` |
| Haryana | 6 | Shapefile | [`boundaries-06-haryana-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-shp.zip) | 23.8 MB | `4ad0859bd987f8ff…` |
| Haryana | 6 | GeoJSON | [`boundaries-06-haryana-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-geojson.zip) | 17.3 MB | `2b55aa580a395de2…` |
| Haryana | 6 | Parquet | [`boundaries-06-haryana-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-parquet.zip) | 20.3 MB | `c0d1ca56c4743cfa…` |
| Himachal Pradesh | 2 | Shapefile | [`boundaries-02-himachal-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-02-himachal-pradesh-shp.zip) | 7.4 MB | `119db22f2ab868a2…` |
| Himachal Pradesh | 2 | GeoJSON | [`boundaries-02-himachal-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-02-himachal-pradesh-geojson.zip) | 5.1 MB | `5ab5eff1d55ef180…` |
| Himachal Pradesh | 2 | Parquet | [`boundaries-02-himachal-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-02-himachal-pradesh-parquet.zip) | 6.1 MB | `c255cdb3d5b47aca…` |
| Jammu & Kashmir | 1 | Shapefile | [`boundaries-01-jammu-and-kashmir-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-01-jammu-and-kashmir-shp.zip) | 3.6 MB | `f51cad829c19f607…` |
| Jammu & Kashmir | 1 | GeoJSON | [`boundaries-01-jammu-and-kashmir-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-01-jammu-and-kashmir-geojson.zip) | 2.7 MB | `966deeae7807c5dd…` |
| Jammu & Kashmir | 1 | Parquet | [`boundaries-01-jammu-and-kashmir-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-01-jammu-and-kashmir-parquet.zip) | 3.1 MB | `034219fd95e5ca0d…` |
| Jharkhand | 20 | Shapefile | [`boundaries-20-jharkhand-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-20-jharkhand-shp.zip) | 37.8 MB | `6bbe22924b06fdbe…` |
| Jharkhand | 20 | GeoJSON | [`boundaries-20-jharkhand-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-20-jharkhand-geojson.zip) | 27.8 MB | `6134892df908b7a7…` |
| Jharkhand | 20 | Parquet | [`boundaries-20-jharkhand-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-20-jharkhand-parquet.zip) | 32.0 MB | `5d9e108c6e9280be…` |
| Karnataka | 29 | Shapefile | [`boundaries-29-karnataka-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-29-karnataka-shp.zip) | 54.3 MB | `300f55cfbd0f5d09…` |
| Karnataka | 29 | GeoJSON | [`boundaries-29-karnataka-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-29-karnataka-geojson.zip) | 39.6 MB | `3258961119a8b9c5…` |
| Karnataka | 29 | Parquet | [`boundaries-29-karnataka-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-29-karnataka-parquet.zip) | 45.7 MB | `15d4d8457e7a000c…` |
| Kerala | 32 | Shapefile | [`boundaries-32-kerala-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-32-kerala-shp.zip) | 18.6 MB | `17f9e7c9edd681d5…` |
| Kerala | 32 | GeoJSON | [`boundaries-32-kerala-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-32-kerala-geojson.zip) | 13.0 MB | `6c7355a5b57bc405…` |
| Kerala | 32 | Parquet | [`boundaries-32-kerala-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-32-kerala-parquet.zip) | 14.6 MB | `eab842ea97049d5b…` |
| Ladakh | 37 | Shapefile | [`boundaries-37-ladakh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-37-ladakh-shp.zip) | 0.7 MB | `1d6fcdde4de59ba3…` |
| Ladakh | 37 | GeoJSON | [`boundaries-37-ladakh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-37-ladakh-geojson.zip) | 0.5 MB | `8b0183ad667e5ffe…` |
| Ladakh | 37 | Parquet | [`boundaries-37-ladakh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-37-ladakh-parquet.zip) | 0.8 MB | `84a26a702c765c07…` |
| Lakshadweep | 31 | Shapefile | [`boundaries-31-lakshadweep-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-shp.zip) | 0.1 MB | `d91c1218d6e6e237…` |
| Lakshadweep | 31 | GeoJSON | [`boundaries-31-lakshadweep-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-geojson.zip) | 93 KB | `e2f9705f62e3dd63…` |
| Lakshadweep | 31 | Parquet | [`boundaries-31-lakshadweep-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-parquet.zip) | 0.2 MB | `5b6de00c8389cdbd…` |
| Madhya Pradesh | 23 | Shapefile | [`boundaries-23-madhya-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-23-madhya-pradesh-shp.zip) | 172.0 MB | `4b0c89a348f82a19…` |
| Madhya Pradesh | 23 | GeoJSON | [`boundaries-23-madhya-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-23-madhya-pradesh-geojson.zip) | 122.1 MB | `fa1f9ae35b904fe9…` |
| Madhya Pradesh | 23 | Parquet | [`boundaries-23-madhya-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-23-madhya-pradesh-parquet.zip) | 135.6 MB | `c619bc15afe41bca…` |
| Maharashtra | 27 | Shapefile | [`boundaries-27-maharashtra-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-27-maharashtra-shp.zip) | 271.6 MB | `e8aa749fe2764225…` |
| Maharashtra | 27 | GeoJSON | [`boundaries-27-maharashtra-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-27-maharashtra-geojson.zip) | 189.4 MB | `8b2f68447635a607…` |
| Maharashtra | 27 | Parquet | [`boundaries-27-maharashtra-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-27-maharashtra-parquet.zip) | 207.5 MB | `02bf825d56c2de67…` |
| Manipur | 14 | Shapefile | [`boundaries-14-manipur-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-14-manipur-shp.zip) | 3.5 MB | `b9a786cffb281f04…` |
| Manipur | 14 | GeoJSON | [`boundaries-14-manipur-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-14-manipur-geojson.zip) | 2.3 MB | `82d82f9e4be887f5…` |
| Manipur | 14 | Parquet | [`boundaries-14-manipur-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-14-manipur-parquet.zip) | 2.8 MB | `775172ee7c836fb3…` |
| Meghalaya | 17 | Shapefile | [`boundaries-17-meghalaya-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-17-meghalaya-shp.zip) | 2.1 MB | `698c668b217ad074…` |
| Meghalaya | 17 | GeoJSON | [`boundaries-17-meghalaya-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-17-meghalaya-geojson.zip) | 1.4 MB | `e1c29972ee228edc…` |
| Meghalaya | 17 | Parquet | [`boundaries-17-meghalaya-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-17-meghalaya-parquet.zip) | 2.1 MB | `c0c140aa8c4e45dd…` |
| Mizoram | 15 | Shapefile | [`boundaries-15-mizoram-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-15-mizoram-shp.zip) | 3.5 MB | `c933ae42ddb99d03…` |
| Mizoram | 15 | GeoJSON | [`boundaries-15-mizoram-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-15-mizoram-geojson.zip) | 2.3 MB | `89e3ced8fec30c99…` |
| Mizoram | 15 | Parquet | [`boundaries-15-mizoram-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-15-mizoram-parquet.zip) | 2.9 MB | `0736712dc182a0c1…` |
| Nagaland | 13 | Shapefile | [`boundaries-13-nagaland-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-13-nagaland-shp.zip) | 6.2 MB | `05994ddb943a9cd1…` |
| Nagaland | 13 | GeoJSON | [`boundaries-13-nagaland-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-13-nagaland-geojson.zip) | 4.2 MB | `a325909e93d43770…` |
| Nagaland | 13 | Parquet | [`boundaries-13-nagaland-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-13-nagaland-parquet.zip) | 4.4 MB | `bcfbf86f6c54d63d…` |
| Odisha | 21 | Shapefile | [`boundaries-21-odisha-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-shp.zip) | 78.5 MB | `4cf2150eb504b456…` |
| Odisha | 21 | GeoJSON | [`boundaries-21-odisha-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-geojson.zip) | 57.6 MB | `c2afabdd32deeb93…` |
| Odisha | 21 | Parquet | [`boundaries-21-odisha-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-parquet.zip) | 64.7 MB | `1d3bbe9e1c78cb74…` |
| Puducherry | 34 | Shapefile | [`boundaries-34-puducherry-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-shp.zip) | 0.6 MB | `64a08789437c9a59…` |
| Puducherry | 34 | GeoJSON | [`boundaries-34-puducherry-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-geojson.zip) | 0.4 MB | `8eb939a5c6f96918…` |
| Puducherry | 34 | Parquet | [`boundaries-34-puducherry-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-parquet.zip) | 0.7 MB | `ae81920fe0312e8d…` |
| Punjab | 3 | Shapefile | [`boundaries-03-punjab-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-03-punjab-shp.zip) | 32.9 MB | `87d64738bdc63811…` |
| Punjab | 3 | GeoJSON | [`boundaries-03-punjab-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-03-punjab-geojson.zip) | 24.0 MB | `fbc90de86ca88d54…` |
| Punjab | 3 | Parquet | [`boundaries-03-punjab-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-03-punjab-parquet.zip) | 28.2 MB | `53535dbea43fe3ce…` |
| Rajasthan | 8 | Shapefile | [`boundaries-08-rajasthan-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-08-rajasthan-shp.zip) | 90.2 MB | `c99d20268d58685a…` |
| Rajasthan | 8 | GeoJSON | [`boundaries-08-rajasthan-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-08-rajasthan-geojson.zip) | 65.9 MB | `877675717deddd5f…` |
| Rajasthan | 8 | Parquet | [`boundaries-08-rajasthan-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-08-rajasthan-parquet.zip) | 74.6 MB | `0ddf3b061e426b4d…` |
| Sikkim | 11 | Shapefile | [`boundaries-11-sikkim-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-11-sikkim-shp.zip) | 1.3 MB | `581c279e392d2d70…` |
| Sikkim | 11 | GeoJSON | [`boundaries-11-sikkim-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-11-sikkim-geojson.zip) | 0.9 MB | `16edc20e99b4b66c…` |
| Sikkim | 11 | Parquet | [`boundaries-11-sikkim-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-11-sikkim-parquet.zip) | 1.3 MB | `e1a3df7399e76f9a…` |
| Tamil Nadu | 33 | Shapefile | [`boundaries-33-tamil-nadu-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-33-tamil-nadu-shp.zip) | 59.6 MB | `7103126c323e9a3d…` |
| Tamil Nadu | 33 | GeoJSON | [`boundaries-33-tamil-nadu-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-33-tamil-nadu-geojson.zip) | 42.9 MB | `ebfd90024fed9bf1…` |
| Tamil Nadu | 33 | Parquet | [`boundaries-33-tamil-nadu-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-33-tamil-nadu-parquet.zip) | 49.3 MB | `5fa596772d601a01…` |
| Telangana | 36 | Shapefile | [`boundaries-36-telangana-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-36-telangana-shp.zip) | 34.0 MB | `a79988cd16e8ba3f…` |
| Telangana | 36 | GeoJSON | [`boundaries-36-telangana-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-36-telangana-geojson.zip) | 25.4 MB | `e0f92c953bf7db21…` |
| Telangana | 36 | Parquet | [`boundaries-36-telangana-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-36-telangana-parquet.zip) | 28.8 MB | `64de2a9af637a18c…` |
| Tripura | 16 | Shapefile | [`boundaries-16-tripura-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-shp.zip) | 7.7 MB | `0d442cdd44cf1356…` |
| Tripura | 16 | GeoJSON | [`boundaries-16-tripura-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-geojson.zip) | 5.3 MB | `b53eb2bae9e77744…` |
| Tripura | 16 | Parquet | [`boundaries-16-tripura-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-parquet.zip) | 6.7 MB | `1759708282bc7478…` |
| Uttar Pradesh | 9 | Shapefile | [`boundaries-09-uttar-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-09-uttar-pradesh-shp.zip) | 170.5 MB | `b5dc239c02f4dbc8…` |
| Uttar Pradesh | 9 | GeoJSON | [`boundaries-09-uttar-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-09-uttar-pradesh-geojson.zip) | 125.2 MB | `73d1abc2a62a8634…` |
| Uttar Pradesh | 9 | Parquet | [`boundaries-09-uttar-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-09-uttar-pradesh-parquet.zip) | 144.8 MB | `e19107babb6b5ec2…` |
| Uttarakhand | 5 | Shapefile | [`boundaries-05-uttarakhand-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-05-uttarakhand-shp.zip) | 30.8 MB | `2cd30ced6b210049…` |
| Uttarakhand | 5 | GeoJSON | [`boundaries-05-uttarakhand-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-05-uttarakhand-geojson.zip) | 22.3 MB | `d7af841589ccffab…` |
| Uttarakhand | 5 | Parquet | [`boundaries-05-uttarakhand-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-05-uttarakhand-parquet.zip) | 25.5 MB | `21f708c66e1a03c0…` |
| West Bengal | 19 | Shapefile | [`boundaries-19-west-bengal-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-19-west-bengal-shp.zip) | 62.4 MB | `f1ef23a4501444f5…` |
| West Bengal | 19 | GeoJSON | [`boundaries-19-west-bengal-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-19-west-bengal-geojson.zip) | 44.9 MB | `2d79dd17964f5c33…` |
| West Bengal | 19 | Parquet | [`boundaries-19-west-bengal-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-19-west-bengal-parquet.zip) | 52.2 MB | `808db8c73c50663b…` |

Full checksums: [`checksums.txt`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/checksums.txt) · Everything in one file: [`manifest.json`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/manifest.json)
