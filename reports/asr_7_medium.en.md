# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a8_s3 | OK 1.00 |  | There was just one problem. |
| a8_s5 | BAD 0.83 | ∅ → and clofalate | There was just one problem. And clofalate. |
| a8_s7 | BAD 0.71 | ∅ → the just one problem | There was just one problem. The just one problem. |
| b5_s3 | OK 1.00 |  | So, what happened when important visitors came to see it working? |
| b5_s5 | OK 1.00 |  | So, what happened when important visitors came to see it working? |
| b5_s7 | OK 1.00 |  | So, what happened when important visitors came to see it working? |
| d5_s3 | BAD 0.90 | bal wani → balwani | Three months later, federal prosecutors indict her and her former business partner, Sunny Balwani. |
| d5_s5 | BAD 0.90 | bal wani → balwani | Three months later, federal prosecutors indict her and her former business partner, Sunny Balwani. |
| d5_s7 | BAD 0.90 | bal wani → balwani | Three months later, federal prosecutors indict her and her former business partner, Sunny Balwani. |
| d7_s3 | OK 1.00 |  | On the charges about patients, she is acquitted. |
| d7_s5 | OK 1.00 |  | On the charges about patients, she is acquitted. |
| d7_s7 | OK 1.00 |  | On the charges about patients, she is acquitted. |
| e7b_s3 | OK 1.00 |  | several critics make a narrower point the film is a portrait it is not a retrial |
| e7b_s5 | OK 1.00 |  | Several critics make a narrower point. The film is a portrait. It is not a retrial. |
| e7b_s7 | CHECK 0.94 | narrower → narrow | several critics make a narrow point the film is a portrait it is not a retrial |

6 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| a8_s7 | just@2.6s p0.44 |
| d7_s3 | On@0.0s p0.45 |
| d7_s5 | On@0.0s p0.37 |
| d7_s7 | On@0.0s p0.37, patients,@1.3s p0.46 |
| e7b_s3 | several@0.0s p0.07 |
| e7b_s5 | Several@0.0s p0.08 |
| e7b_s7 | several@0.0s p0.09 |
