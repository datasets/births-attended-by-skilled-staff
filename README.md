In 1993 about one in three births in India was attended by a trained health worker, such as a doctor, nurse or midwife. By 2021 it was nine in ten, and more than half of that rise came between 2008 and 2014. Across the world the share went from 62% in 2000 to 83% in 2019. This dataset gives the figures for 206 countries and territories, the earliest from 1980.

## What stands out

- **Bhutan, Nepal and Rwanda rose even further than India.** Bhutan went from 12% in 1994 to 99% in 2021, Nepal from 7% in 1991 to 77% in 2019, and Rwanda from 26% in 1992 to 94% in 2020.
- **South Asia has pulled well ahead of sub-Saharan Africa.** Both were at about 40% in 2000. By 2019 South Asia had reached 86% and sub-Saharan Africa 64%. The World Bank's South Asia leaves out Pakistan and Afghanistan, which it groups with the Middle East and North Africa.
- **In Nigeria many women see a health worker in pregnancy but not at the birth.** In 2018, 67% had at least one check-up and 43% had a trained attendant when they gave birth. The World Bank's next figure is 51%, for 2022, but Nigeria's own [health survey of 2023–24](https://www.dhsprogram.com/pubs/pdf/PR157/PR157.pdf) found 46%.
- **Madagascar's share is lower than it was a generation ago**: 57% in 1992 and 46% in 2021.

## Data

`data/births-attended.csv` has one row per place and year, with two percentages: births with a trained attendant, and pregnant women who had at least one check-up with a trained health worker. Years with no figure are left out, and only about a third of the rows have a check-up figure. The `type` column separates countries from the world, seven regions and four income groups.

For deaths in pregnancy and childbirth, see [maternal mortality by country](https://datahub.io/core/maternal-mortality).

## Caveats

- **Most poorer countries have a figure only every few years, from a survey.** Women are asked about births up to five years earlier. Countries where most births are in hospital often use health records instead.
- **"Trained" does not mean the same everywhere.** It usually means doctors, nurses and midwives, but some countries [count other trained staff](https://unstats.un.org/sdgs/metadata/files/Metadata-03-01-02.pdf), and the figure says nothing about the quality of care.
- **Short jumps may not be real.** Bangladesh shows 68% in 2017 and 53% in 2018.
- **World and regional figures are modelled averages**, given for 2000, 2010 and 2019, and for some groups 1990.
- **Recent years are thin.** Only three countries have a 2022 figure, and some of the lowest are old: Eritrea's 34% is from 2010.

## Source and licence

UNICEF and WHO compile the figures in a joint database. We take them from the World Bank's [World Development Indicators](https://data.worldbank.org/indicator/SH.STA.BRTC.ZS), which licenses them under [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by). Credit the World Bank, UNICEF and WHO. Percentages are rounded to two decimals.

## Upkeep

Updated every time the World Bank adds new figures, which is irregular. A job checks monthly and saves any change that passes a data check. UNICEF and WHO revise their own database once a year, so it can be ahead of this copy.
