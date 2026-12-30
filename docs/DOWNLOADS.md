# Downloads

Files made 2026-12-30. Every link points at the latest release.

All states together: Shapefile 1.49 GB, GeoJSON 0.28 GB, Parquet 1.21 GB. If you want the whole country, download bharatlas's all-India files instead (see the README).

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
| Andaman & Nicobar | 35 | Shapefile | [`boundaries-35-andaman-and-nicobar-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-35-andaman-and-nicobar-shp.zip) | 12.4 MB | `9f6868e4cd0beec8…` |
| Andaman & Nicobar | 35 | GeoJSON | [`boundaries-35-andaman-and-nicobar-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-35-andaman-and-nicobar-geojson.zip) | 4.3 MB | `785d3eec7b47bfa2…` |
| Andaman & Nicobar | 35 | Parquet | [`boundaries-35-andaman-and-nicobar-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-35-andaman-and-nicobar-parquet.zip) | 10.8 MB | `66474d791231ec66…` |
| Andhra Pradesh | 28 | Shapefile | [`boundaries-28-andhra-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-28-andhra-pradesh-shp.zip) | 55.4 MB | `ced144ba21839ea0…` |
| Andhra Pradesh | 28 | GeoJSON | [`boundaries-28-andhra-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-28-andhra-pradesh-geojson.zip) | 15.1 MB | `ee371e54cdfd84ad…` |
| Andhra Pradesh | 28 | Parquet | [`boundaries-28-andhra-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-28-andhra-pradesh-parquet.zip) | 45.8 MB | `fd61e7328d2da17e…` |
| Arunachal Pradesh | 12 | Shapefile | [`boundaries-12-arunachal-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-12-arunachal-pradesh-shp.zip) | 1.8 MB | `922ae0e0fff723e8…` |
| Arunachal Pradesh | 12 | GeoJSON | [`boundaries-12-arunachal-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-12-arunachal-pradesh-geojson.zip) | 1.3 MB | `324535f1392022c1…` |
| Arunachal Pradesh | 12 | Parquet | [`boundaries-12-arunachal-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-12-arunachal-pradesh-parquet.zip) | 1.8 MB | `cae2ece6f82e8665…` |
| Assam | 18 | Shapefile | [`boundaries-18-assam-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-shp.zip) | 30.2 MB | `98f9d059fb8bcd31…` |
| Assam | 18 | GeoJSON | [`boundaries-18-assam-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-geojson.zip) | 6.9 MB | `09ef79dfbb568458…` |
| Assam | 18 | Parquet | [`boundaries-18-assam-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-parquet.zip) | 25.8 MB | `c82bb8b5deb0401f…` |
| Bihar | 10 | Shapefile | [`boundaries-10-bihar-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-10-bihar-shp.zip) | 55.0 MB | `cb4b73b642296f65…` |
| Bihar | 10 | GeoJSON | [`boundaries-10-bihar-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-10-bihar-geojson.zip) | 12.4 MB | `a4941257f87c7011…` |
| Bihar | 10 | Parquet | [`boundaries-10-bihar-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-10-bihar-parquet.zip) | 46.7 MB | `c6f456fa9cfc3cf3…` |
| Chandigarh | 4 | Shapefile | [`boundaries-04-chandigarh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-04-chandigarh-shp.zip) | 0.2 MB | `9a476f10bbae59a1…` |
| Chandigarh | 4 | GeoJSON | [`boundaries-04-chandigarh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-04-chandigarh-geojson.zip) | 0.1 MB | `3dcf32a9760caf32…` |
| Chandigarh | 4 | Parquet | [`boundaries-04-chandigarh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-04-chandigarh-parquet.zip) | 0.3 MB | `c51ab11279a475da…` |
| Chhattisgarh | 22 | Shapefile | [`boundaries-22-chhattisgarh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-22-chhattisgarh-shp.zip) | 62.0 MB | `e8c676fff22685ef…` |
| Chhattisgarh | 22 | GeoJSON | [`boundaries-22-chhattisgarh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-22-chhattisgarh-geojson.zip) | 9.3 MB | `21da9ade17acd462…` |
| Chhattisgarh | 22 | Parquet | [`boundaries-22-chhattisgarh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-22-chhattisgarh-parquet.zip) | 50.5 MB | `c62262e0cee7c60b…` |
| Dadra, Nagar Haveli, Daman & Diu | 38 | Shapefile | [`boundaries-38-dadra-nagar-haveli-daman-and-diu-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-38-dadra-nagar-haveli-daman-and-diu-shp.zip) | 0.4 MB | `12ffaebddb8d0933…` |
| Dadra, Nagar Haveli, Daman & Diu | 38 | GeoJSON | [`boundaries-38-dadra-nagar-haveli-daman-and-diu-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-38-dadra-nagar-haveli-daman-and-diu-geojson.zip) | 0.1 MB | `074d2c5cd78bef1b…` |
| Dadra, Nagar Haveli, Daman & Diu | 38 | Parquet | [`boundaries-38-dadra-nagar-haveli-daman-and-diu-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-38-dadra-nagar-haveli-daman-and-diu-parquet.zip) | 0.5 MB | `71bf06212ec5eeda…` |
| Delhi | 7 | Shapefile | [`boundaries-07-delhi-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-07-delhi-shp.zip) | 7.1 MB | `c24aec4a489bff03…` |
| Delhi | 7 | GeoJSON | [`boundaries-07-delhi-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-07-delhi-geojson.zip) | 1.9 MB | `5ce0428a2fdec199…` |
| Delhi | 7 | Parquet | [`boundaries-07-delhi-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-07-delhi-parquet.zip) | 5.8 MB | `9c2d7b58034f269c…` |
| Goa | 30 | Shapefile | [`boundaries-30-goa-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-shp.zip) | 2.5 MB | `15c9ddc5678b378a…` |
| Goa | 30 | GeoJSON | [`boundaries-30-goa-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-geojson.zip) | 0.7 MB | `5b907d8623e46799…` |
| Goa | 30 | Parquet | [`boundaries-30-goa-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-parquet.zip) | 2.4 MB | `f393edbb2438d63e…` |
| Gujarat | 24 | Shapefile | [`boundaries-24-gujarat-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-24-gujarat-shp.zip) | 85.2 MB | `712f804e74dfe2ee…` |
| Gujarat | 24 | GeoJSON | [`boundaries-24-gujarat-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-24-gujarat-geojson.zip) | 13.9 MB | `8cea564b9888e827…` |
| Gujarat | 24 | Parquet | [`boundaries-24-gujarat-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-24-gujarat-parquet.zip) | 67.9 MB | `50e86ede84f7b14f…` |
| Haryana | 6 | Shapefile | [`boundaries-06-haryana-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-shp.zip) | 23.8 MB | `5b609e914d328cc0…` |
| Haryana | 6 | GeoJSON | [`boundaries-06-haryana-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-geojson.zip) | 5.0 MB | `da1b33f1e178dc21…` |
| Haryana | 6 | Parquet | [`boundaries-06-haryana-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-parquet.zip) | 20.3 MB | `dcb4e1c4fd50f61b…` |
| Himachal Pradesh | 2 | Shapefile | [`boundaries-02-himachal-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-02-himachal-pradesh-shp.zip) | 7.4 MB | `40c1115604ac3472…` |
| Himachal Pradesh | 2 | GeoJSON | [`boundaries-02-himachal-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-02-himachal-pradesh-geojson.zip) | 5.1 MB | `f1e3561a7cbc373e…` |
| Himachal Pradesh | 2 | Parquet | [`boundaries-02-himachal-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-02-himachal-pradesh-parquet.zip) | 6.1 MB | `f8fb7516d707be13…` |
| Jammu & Kashmir | 1 | Shapefile | [`boundaries-01-jammu-and-kashmir-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-01-jammu-and-kashmir-shp.zip) | 3.6 MB | `2797efb4be54d1c8…` |
| Jammu & Kashmir | 1 | GeoJSON | [`boundaries-01-jammu-and-kashmir-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-01-jammu-and-kashmir-geojson.zip) | 2.7 MB | `1757776a2c822cd1…` |
| Jammu & Kashmir | 1 | Parquet | [`boundaries-01-jammu-and-kashmir-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-01-jammu-and-kashmir-parquet.zip) | 3.1 MB | `442e5394fae09ceb…` |
| Jharkhand | 20 | Shapefile | [`boundaries-20-jharkhand-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-20-jharkhand-shp.zip) | 37.8 MB | `d5854e75bcce7e99…` |
| Jharkhand | 20 | GeoJSON | [`boundaries-20-jharkhand-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-20-jharkhand-geojson.zip) | 6.6 MB | `d33e8f84a0d642bc…` |
| Jharkhand | 20 | Parquet | [`boundaries-20-jharkhand-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-20-jharkhand-parquet.zip) | 32.0 MB | `9b89416adf4c449c…` |
| Karnataka | 29 | Shapefile | [`boundaries-29-karnataka-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-29-karnataka-shp.zip) | 54.3 MB | `9938aed6b01f0e04…` |
| Karnataka | 29 | GeoJSON | [`boundaries-29-karnataka-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-29-karnataka-geojson.zip) | 13.9 MB | `d67d0b39ed871cf0…` |
| Karnataka | 29 | Parquet | [`boundaries-29-karnataka-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-29-karnataka-parquet.zip) | 45.7 MB | `27df2fc306e4057d…` |
| Kerala | 32 | Shapefile | [`boundaries-32-kerala-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-32-kerala-shp.zip) | 18.6 MB | `be2888590de7ab5a…` |
| Kerala | 32 | GeoJSON | [`boundaries-32-kerala-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-32-kerala-geojson.zip) | 6.8 MB | `19ee37ce30ddc277…` |
| Kerala | 32 | Parquet | [`boundaries-32-kerala-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-32-kerala-parquet.zip) | 14.6 MB | `c5d969d4bfe1c1a7…` |
| Ladakh | 37 | Shapefile | [`boundaries-37-ladakh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-37-ladakh-shp.zip) | 0.7 MB | `3c6ebe0b396f5269…` |
| Ladakh | 37 | GeoJSON | [`boundaries-37-ladakh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-37-ladakh-geojson.zip) | 0.5 MB | `bbe71c9bc5bd6fb0…` |
| Ladakh | 37 | Parquet | [`boundaries-37-ladakh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-37-ladakh-parquet.zip) | 0.8 MB | `d79a24be0ef5afa2…` |
| Lakshadweep | 31 | Shapefile | [`boundaries-31-lakshadweep-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-shp.zip) | 0.1 MB | `4975888f7ec8b3bb…` |
| Lakshadweep | 31 | GeoJSON | [`boundaries-31-lakshadweep-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-geojson.zip) | 59 KB | `c23e83322e38c5a2…` |
| Lakshadweep | 31 | Parquet | [`boundaries-31-lakshadweep-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-parquet.zip) | 0.2 MB | `8eab46dc5ffd06d4…` |
| Madhya Pradesh | 23 | Shapefile | [`boundaries-23-madhya-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-23-madhya-pradesh-shp.zip) | 172.0 MB | `8014bcf9df55203c…` |
| Madhya Pradesh | 23 | GeoJSON | [`boundaries-23-madhya-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-23-madhya-pradesh-geojson.zip) | 30.5 MB | `f9606b02c4336d1c…` |
| Madhya Pradesh | 23 | Parquet | [`boundaries-23-madhya-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-23-madhya-pradesh-parquet.zip) | 135.6 MB | `1fb6f944af618ee1…` |
| Maharashtra | 27 | Shapefile | [`boundaries-27-maharashtra-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-27-maharashtra-shp.zip) | 271.6 MB | `b92d3df2ce87fe49…` |
| Maharashtra | 27 | GeoJSON | [`boundaries-27-maharashtra-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-27-maharashtra-geojson.zip) | 29.7 MB | `e69cade0b44723c3…` |
| Maharashtra | 27 | Parquet | [`boundaries-27-maharashtra-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-27-maharashtra-parquet.zip) | 207.5 MB | `d6631aca0c61d310…` |
| Manipur | 14 | Shapefile | [`boundaries-14-manipur-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-14-manipur-shp.zip) | 3.5 MB | `3501abb5493233f3…` |
| Manipur | 14 | GeoJSON | [`boundaries-14-manipur-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-14-manipur-geojson.zip) | 2.3 MB | `a33fedbe5cd627fd…` |
| Manipur | 14 | Parquet | [`boundaries-14-manipur-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-14-manipur-parquet.zip) | 2.8 MB | `26772a045fef2e1f…` |
| Meghalaya | 17 | Shapefile | [`boundaries-17-meghalaya-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-17-meghalaya-shp.zip) | 2.1 MB | `0a737caebf035f1e…` |
| Meghalaya | 17 | GeoJSON | [`boundaries-17-meghalaya-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-17-meghalaya-geojson.zip) | 1.4 MB | `9d02f08379127655…` |
| Meghalaya | 17 | Parquet | [`boundaries-17-meghalaya-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-17-meghalaya-parquet.zip) | 2.1 MB | `3311f2974bfc6588…` |
| Mizoram | 15 | Shapefile | [`boundaries-15-mizoram-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-15-mizoram-shp.zip) | 3.5 MB | `14899d53980169a6…` |
| Mizoram | 15 | GeoJSON | [`boundaries-15-mizoram-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-15-mizoram-geojson.zip) | 2.3 MB | `2a4807ab26d8a3bd…` |
| Mizoram | 15 | Parquet | [`boundaries-15-mizoram-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-15-mizoram-parquet.zip) | 2.9 MB | `847732cd6b4aaf03…` |
| Nagaland | 13 | Shapefile | [`boundaries-13-nagaland-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-13-nagaland-shp.zip) | 6.2 MB | `6b38c37ec90d7839…` |
| Nagaland | 13 | GeoJSON | [`boundaries-13-nagaland-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-13-nagaland-geojson.zip) | 4.2 MB | `9e3279d0542b5c31…` |
| Nagaland | 13 | Parquet | [`boundaries-13-nagaland-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-13-nagaland-parquet.zip) | 4.4 MB | `0d8397898ca86b03…` |
| Odisha | 21 | Shapefile | [`boundaries-21-odisha-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-shp.zip) | 78.5 MB | `a8f805d731a9fa75…` |
| Odisha | 21 | GeoJSON | [`boundaries-21-odisha-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-geojson.zip) | 12.5 MB | `aa212e554b0a1fe2…` |
| Odisha | 21 | Parquet | [`boundaries-21-odisha-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-parquet.zip) | 64.7 MB | `d779899520f0bdda…` |
| Puducherry | 34 | Shapefile | [`boundaries-34-puducherry-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-shp.zip) | 0.6 MB | `4fb0cbef5dad97da…` |
| Puducherry | 34 | GeoJSON | [`boundaries-34-puducherry-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-geojson.zip) | 0.2 MB | `85cfbb148c90f19d…` |
| Puducherry | 34 | Parquet | [`boundaries-34-puducherry-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-parquet.zip) | 0.7 MB | `0548952799e82376…` |
| Punjab | 3 | Shapefile | [`boundaries-03-punjab-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-03-punjab-shp.zip) | 32.9 MB | `d9088e46ca63a0b2…` |
| Punjab | 3 | GeoJSON | [`boundaries-03-punjab-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-03-punjab-geojson.zip) | 5.8 MB | `58d3f5a2f2bc1d5b…` |
| Punjab | 3 | Parquet | [`boundaries-03-punjab-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-03-punjab-parquet.zip) | 28.2 MB | `057edde418e64036…` |
| Rajasthan | 8 | Shapefile | [`boundaries-08-rajasthan-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-08-rajasthan-shp.zip) | 90.2 MB | `de065846fdb59a08…` |
| Rajasthan | 8 | GeoJSON | [`boundaries-08-rajasthan-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-08-rajasthan-geojson.zip) | 16.1 MB | `cdd95d63c027512f…` |
| Rajasthan | 8 | Parquet | [`boundaries-08-rajasthan-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-08-rajasthan-parquet.zip) | 74.6 MB | `506c3d9285827516…` |
| Sikkim | 11 | Shapefile | [`boundaries-11-sikkim-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-11-sikkim-shp.zip) | 1.3 MB | `42e8d4d0370cf140…` |
| Sikkim | 11 | GeoJSON | [`boundaries-11-sikkim-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-11-sikkim-geojson.zip) | 0.9 MB | `c2722e954c1fcd74…` |
| Sikkim | 11 | Parquet | [`boundaries-11-sikkim-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-11-sikkim-parquet.zip) | 1.3 MB | `9d13ad3765eb59e0…` |
| Tamil Nadu | 33 | Shapefile | [`boundaries-33-tamil-nadu-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-33-tamil-nadu-shp.zip) | 59.6 MB | `a465d17599d9ba72…` |
| Tamil Nadu | 33 | GeoJSON | [`boundaries-33-tamil-nadu-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-33-tamil-nadu-geojson.zip) | 12.6 MB | `511d1196cc533e8e…` |
| Tamil Nadu | 33 | Parquet | [`boundaries-33-tamil-nadu-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-33-tamil-nadu-parquet.zip) | 49.3 MB | `e38464d6b47ce5d2…` |
| Telangana | 36 | Shapefile | [`boundaries-36-telangana-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-36-telangana-shp.zip) | 34.0 MB | `78a07fb472819531…` |
| Telangana | 36 | GeoJSON | [`boundaries-36-telangana-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-36-telangana-geojson.zip) | 8.9 MB | `83bb0642bbb6ccfc…` |
| Telangana | 36 | Parquet | [`boundaries-36-telangana-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-36-telangana-parquet.zip) | 28.8 MB | `ec68b18fbab818f6…` |
| Tripura | 16 | Shapefile | [`boundaries-16-tripura-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-shp.zip) | 7.7 MB | `497d11c24c179935…` |
| Tripura | 16 | GeoJSON | [`boundaries-16-tripura-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-geojson.zip) | 2.0 MB | `f5f72b86bbb3b1ed…` |
| Tripura | 16 | Parquet | [`boundaries-16-tripura-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-parquet.zip) | 6.7 MB | `d1197072036fab23…` |
| Uttar Pradesh | 9 | Shapefile | [`boundaries-09-uttar-pradesh-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-09-uttar-pradesh-shp.zip) | 170.5 MB | `bfd40d06205ec346…` |
| Uttar Pradesh | 9 | GeoJSON | [`boundaries-09-uttar-pradesh-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-09-uttar-pradesh-geojson.zip) | 27.1 MB | `4718db4eb667c91a…` |
| Uttar Pradesh | 9 | Parquet | [`boundaries-09-uttar-pradesh-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-09-uttar-pradesh-parquet.zip) | 144.8 MB | `8450a36b87553f81…` |
| Uttarakhand | 5 | Shapefile | [`boundaries-05-uttarakhand-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-05-uttarakhand-shp.zip) | 30.8 MB | `a5acfa172ffa9fe6…` |
| Uttarakhand | 5 | GeoJSON | [`boundaries-05-uttarakhand-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-05-uttarakhand-geojson.zip) | 4.0 MB | `1baf3f387ff0379f…` |
| Uttarakhand | 5 | Parquet | [`boundaries-05-uttarakhand-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-05-uttarakhand-parquet.zip) | 25.5 MB | `b9f5bc5cd19ece1d…` |
| West Bengal | 19 | Shapefile | [`boundaries-19-west-bengal-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-19-west-bengal-shp.zip) | 62.4 MB | `6c91792713713130…` |
| West Bengal | 19 | GeoJSON | [`boundaries-19-west-bengal-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-19-west-bengal-geojson.zip) | 10.7 MB | `4beb5a856f1ec0d6…` |
| West Bengal | 19 | Parquet | [`boundaries-19-west-bengal-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-19-west-bengal-parquet.zip) | 52.2 MB | `bbcf57a3adfb994c…` |

Full checksums: [`checksums.txt`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/checksums.txt) · Everything in one file: [`manifest.json`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/manifest.json)
