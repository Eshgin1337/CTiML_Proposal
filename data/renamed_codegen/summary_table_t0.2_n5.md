| Model | Benchmark | pass@1 original | pass@1 renamed | pass@1 drop | pass@5 original | pass@5 renamed | pass@5 drop |
|---|---|---:|---:|---:|---:|---:|---:|
| Full FT | HumanEval | 96.8 | 66.0 | **−30.9** | 96.8 | 68.5 | **−28.4** |
| Full FT | DyCodeEval | 60.2 | 18.5 | **−41.8** | 64.2 | 20.8 | **−43.5** |
| Full FT | DyCodeEval any-of-5 | 80.6 | 33.4 | **−47.2** | 84.2 | 37.0 | **−47.2** |
| PEFT (LoRA) | HumanEval | 78.7 | 40.5 | **−38.3** | 84.2 | 50.4 | **−33.9** |
| PEFT (LoRA) | DyCodeEval | 15.3 | 7.0 | **−8.2** | 20.3 | 10.4 | **−9.9** |
| PEFT (LoRA) | DyCodeEval any-of-5 | 32.6 | 19.1 | **−13.5** | 40.2 | 26.8 | **−13.4** |
| Base | HumanEval | 12.9 | 10.7 | **−2.2** | 17.3 | 15.8 | **−1.6** |
| Base | DyCodeEval | 8.3 | 4.6 | **−3.8** | 12.6 | 8.0 | **−4.6** |
| Base | DyCodeEval any-of-5 | 14.5 | 11.3 | **−3.1** | 20.5 | 16.5 | **−3.9** |
