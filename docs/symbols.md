# Reading a variable name

Every variable in the collection has a name: `QA`, `QJXA`, `Q10JNA`,
`delta-QA_H`. Names follow a grammar, so one can be read rather than
looked up. `QJXA` is not a code to memorise: it is a quantity, a time
step and a statistic written side by side.

## The core

At the core of a name, a quantity, its time step, and a statistic with
the period it is taken over.

| part      | question                           | values                                                                                                   |
|-----------|------------------------------------|----------------------------------------------------------------------------------------------------------|
| quantity  | which quantity?                    | `Q` discharge · `BF` base flow · `R` precipitation · `T` air temperature · `ETP` potential evapotranspiration |
| time step | over what time step?               | `J` day · `M` month · `S` season · `A` year                                                              |
| statistic | which statistic, over what period? | `N` minimum · `X` maximum, followed by the period, `A` for the year                                      |

A time step without a statistic is the mean over that step for a
quantity that is averaged, and the total for one that accumulates: `QA`
is the annual mean discharge, `RA` the annual precipitation.

So:

```
QJXA    =  Q       J         X           A
           flow  · daily   · maximum   · over the year    the annual maximum daily flow

TM_jan  =  T       M                       _jan
           temp. · monthly               · January        the January mean air temperature

Q10JNA  =  Q       10J       N           A
           flow  · 10-day  · minimum   · over the year    the annual minimum of the 10-day mean flow
```

A number before `J` is a moving window. `QJNA`, `Q3JNA`, `Q10JNA` and
`Q30JNA` are the same concept at four durations, the first one over a
single day. `Q10JNA` is known in French hydrology as VCN10: established
codes such as VCN10, Q90 or Rx1day are notations, shorter and kept for
display, while the name says the computation.

## Percentiles

A number followed by `p` is a percentile, in the non-exceedance sense:
`Q10p` is the daily flow not exceeded 10 % of the time, which hydrology
usually describes as exceeded 90 % of the time and writes Q90. Without a
time step a percentile is taken over the whole record (`Q10p`), with `A`
over each year (`Q10pA`).

## Measures

A measure, in lower case in front of the core, measures something in
each year: a date, a duration, a volume, a share.

| measure        | what it gives                                | example           |
|----------------|----------------------------------------------|-------------------|
| `t`            | the date of the extreme                      | `tQJXA`           |
| `start`, `end` | the first or the last day                    | `startxLF-Q10JNA` |
| `dt`           | a number of days                             | `dtRA_ge20mm`     |
| `v`            | the volume that flowed                       | `vBFA-Wal`        |
| `f`            | a share of the time, or of a parent quantity | `fBF-Wal`         |

An `x` after the measure takes the longest episode: `dtxRA_lt1mm` is the
longest run of dry days in the year.

## Prefixes and suffixes

A **prefix** computes over the whole record, or over a period:

| prefix             | what it produces                                    | example     |
|--------------------|-----------------------------------------------------|-------------|
| `mean-`, `median-` | the mean or the median over the record              | `mean-QA`   |
| `delta-`           | the change between a reference period and a horizon | `delta-QA`  |
| `alpha-`           | the trend slope over the series                     | `alpha-QA`  |
| `rp-`              | the return period of a supplied threshold           | `rp-Q10JNA` |
| `n-`               | a count of years beyond a return level              | `n-QJXA-10` |

A **suffix** qualifies the same quantity:

| suffix                 | meaning                                       |
|------------------------|-----------------------------------------------|
| `-10`, `-5`            | return period in years, as in `Q10JNA-5`      |
| `-Wal`, `-LH`          | a method, here of base-flow separation        |
| `_ge20mm`, `_lt1mm`    | a condition on the days                       |
| `_summer`, `_winter`   | restricted sampling window                    |
| `_jan`…`_dec`, `_DJF`… | one value per month or per season             |
| `_H`                   | a card computed over a projection horizon     |

Put together, `delta-Q10JNA_summer` reads: *the change, between a
reference period and a horizon, of the annual minimum of the 10-day mean
discharge, over the summer window.*

## What a card says beyond its name

A name carries the definition, not the whole method. Three fields of
each card are written for people, at three levels of detail:

- **name**: short, sometimes vernacular, as in *Duration of low flows*.
- **description**: what the variable *is*, scientifically. It is filled
  only when the name does not already carry it.
- **method**: the aggregation, step by step, one sentence per column
  produced, with the parameters.

`card.info("Q10JNA")` prints all three, drawn as the chain of steps that
computes it. The [catalogue](catalogue.md) links to that same drawing for
every card.

!!! note "Name, notation, identifier"
    The name of a variable is the value of `variable` in its card, the
    `id` of the card when it produces that variable alone, and what the
    SKOS export publishes as `skos:notation`, the standard property for a
    code in a notation system. It is the same in both languages. A card may also declare a
    display notation for each language (`alt_variable`), shorter and
    accepted as less precise, such as VCN10.

!!! note "The full grammar"
    This page is the reading guide. The complete rules, including the
    Oberlin system it derives from and the cases it does not cover, live
    in [dev/nomenclature.md](https://github.com/lou-heraut/card/blob/main/dev/nomenclature.md)
    in the repository.
