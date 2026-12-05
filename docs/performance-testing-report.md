# Performance Testing Report -- Cleaning Stock

**Project:** QA Automation -- Cleaning Stock\
**Testing Type:** Performance Testing\
**Tool:** Apache JMeter 5.6.3\
**Execution Date:** 5 December 2026\
**Status:** Completed

## 1. Overview

Performance Testing dilakukan untuk mengetahui kinerja aplikasi web
Cleaning Stock ketika menerima sejumlah HTTP request. Pengujian
menggunakan Apache JMeter 5.6.3 dengan mengakses halaman login melalui
metode HTTP GET.

Tujuan pengujian adalah mengukur response time, throughput, minimum dan
maximum response time, standard deviation, serta error percentage.

## 2. Test Environment

  Component        Description
  ---------------- --------------------------------------------------------
  Application      Cleaning Stock
  Environment      Online / Production
  URL              https://axioo-production.my.id/cleaning/auth/login.php
  Testing Tool     Apache JMeter
  JMeter Version   5.6.3
  Protocol         HTTPS
  HTTP Method      GET
  Test Target      Login Page
  Virtual Users    1

## 3. Test Scenarios

  ------------------------------------------------------------------------
  Test ID   Scenario        Threads      Ramp-up   Loop Count        Total
                                                                  Requests
  --------- ---------- ------------ ------------ ------------ ------------
  PT-001    Baseline              1     1 second          100          100
            -- 100                                            
            Requests                                          

  PT-002    Repeated              1     1 second        1,000        1,000
            Requests                                          
            -- 1,000                                          
            Requests                                          
  ------------------------------------------------------------------------

Kedua skenario menggunakan satu virtual user dengan pengulangan request.
Pengujian ini bukan simulasi 100 atau 1.000 pengguna yang mengakses
secara bersamaan.

## 4. Test Results

### 4.1 PT-001 -- 100 Requests

  Metric                              Result
  ----------------------- ------------------
  Total Samples                          100
  Average Response Time               249 ms
  Minimum Response Time                82 ms
  Maximum Response Time             1,505 ms
  Standard Deviation               251.89 ms
  Error Percentage                     0.00%
  Throughput                4.0 requests/sec
  Received KB/sec                      78.07
  Sent KB/sec                           0.57
  Average Bytes                     20,048.6

### 4.2 PT-002 -- 1,000 Requests

  Metric                               Result
  ----------------------- -------------------
  Total Samples                         1,000
  Average Response Time                 84 ms
  Minimum Response Time                 47 ms
  Maximum Response Time              1,361 ms
  Standard Deviation                 55.41 ms
  Error Percentage                      0.00%
  Throughput                11.3 requests/sec
  Received KB/sec                      221.93
  Sent KB/sec                            1.63
  Average Bytes                      20,048.6

## 5. Performance Comparison

  Metric                 100 Requests   1,000 Requests
  -------------------- -------------- ----------------
  Total Samples                   100            1,000
  Average                      249 ms            84 ms
  Minimum                       82 ms            47 ms
  Maximum                    1,505 ms         1,361 ms
  Standard Deviation        251.89 ms         55.41 ms
  Error                         0.00%            0.00%
  Throughput                  4.0/sec         11.3/sec

### 5.1 Response Time

Average response time decreased from 249 ms in PT-001 to 84 ms in
PT-002. This means the average response time recorded during the second
test was lower. However, this does not prove that increasing request
volume makes the application faster. Network conditions, server cache,
and server workload may influence the results.

### 5.2 Error Rate

Both scenarios recorded an error percentage of 0.00%. This means JMeter
did not report failed HTTP samples during the two executions. A zero
error rate alone does not guarantee that every returned page contains
correct application content.

### 5.3 Throughput

Throughput increased from 4.0 requests per second to 11.3 requests per
second. The second execution therefore recorded a higher request
processing rate.

## 6. Findings

1.  Both scenarios completed with 0.00% reported errors.
2.  PT-001 recorded an average response time of 249 ms.
3.  PT-002 recorded an average response time of 84 ms.
4.  The highest response time occurred in PT-001 at 1,505 ms.
5.  The highest throughput was recorded in PT-002 at 11.3 requests per
    second.
6.  Both scenarios used only one virtual user, so concurrent-user
    capacity has not been evaluated.

## 7. Conclusion

Based on the performance testing conducted using Apache JMeter 5.6.3,
the Cleaning Stock login page processed 100 and 1,000 HTTP GET requests
without any errors reported by JMeter.

The 100-request scenario recorded an average response time of 249 ms,
while the 1,000-request scenario recorded 84 ms. The results indicate
that the tested login endpoint responded successfully during both test
executions.

Nevertheless, testing was limited to one virtual user and one GET
endpoint. Therefore, the results cannot determine the application's
maximum capacity or its ability to handle multiple concurrent users.

## 8. Evidence and Documentation

Include the following evidence in the repository:

  -----------------------------------------------------------------------------
  Evidence ID             Description             Suggested File
  ----------------------- ----------------------- -----------------------------
  PT-EV-001               Thread Group            `PT-001-Thread-Group.png`
                          configuration -- 100    
                          requests                

  PT-EV-002               Summary Report -- 100   `PT-001-Summary-Report.png`
                          requests                

  PT-EV-003               Thread Group            `PT-002-Thread-Group.png`
                          configuration -- 1,000  
                          requests                

  PT-EV-004               Summary Report -- 1,000 `PT-002-Summary-Report.png`
                          requests                
  -----------------------------------------------------------------------------

JMeter test plan files: - `PT-001-100-Request.jmx` -
`PT-002-1000-Request.jmx`

## 9. Testing Limitations

-   Testing was performed against one login page.
-   Only HTTP GET requests were executed.
-   Only one virtual user was configured.
-   Concurrent-user performance was not evaluated.
-   No stress, spike, or endurance testing was performed.
-   No predefined performance acceptance threshold was available.
-   Results represent the conditions during the recorded test executions
    and may vary under different network or server conditions.

------------------------------------------------------------------------

**Report Status:** Completed\
**Testing Tool:** Apache JMeter 5.6.3\
**Project:** QA Automation -- Cleaning Stock
