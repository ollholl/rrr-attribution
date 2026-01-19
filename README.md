# RRR Climate Attribution

Climate attribution analysis for Norwegian weather stations using the RRR method (Räisänen-Ruokolainen-Rantanen).

This tool calculates probability distributions of monthly, seasonal, and annual mean temperatures in a changing climate, allowing you to attribute observed temperatures to human-caused climate change.

## Method

The RRR method modifies observed temperature time series using:
1. Time series of global mean temperature (HadCRUT5)
2. CMIP6-based coefficients for local temperature changes normalized by global warming

**Reference**: Rantanen et al. (2024): *A method for estimating the effect of climate change on monthly mean temperatures*. Atmospheric Science Letters, 25(6), e1216. https://doi.org/10.1002/asl.1216

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Frost API credentials

Register at [frost.met.no](https://frost.met.no/howto.html) to get a client ID for accessing Norwegian weather station data.

Create a `.env` file in the repo root:

```
FROST_CLIENT_ID=your_client_id_here
```

### 3. Find a weather station

```bash
python find_station.py Oslo
```

This will list stations matching your search. Note the station ID (e.g., `SN18700` for Oslo Blindern).

### 4. Check data availability

```bash
python check_station_data.py SN18700 17
```

This checks how many years of data are available for annual mean (17) at the station. The method works best with 50+ years of data.

### 5. Configure and run

Edit `config.yaml` to set your station and analysis parameters, then run:

```bash
python distribution_generator_with_config.py config.yaml
```

## Configuration

Key settings in `config.yaml`:

| Parameter | Description |
|-----------|-------------|
| `station.id` | Frost station ID (e.g., "SN18700") |
| `analysis.target_mon` | 1-12 = month, 13-16 = season, 17 = annual |
| `analysis.y_target` | Year to attribute (e.g., 2025) |
| `analysis.ssp` | Future scenario (ssp119, ssp126, ssp245, ssp370, ssp585) |
| `general_settings.n_bts` | Bootstrap iterations (10 for testing, 1000 for publication) |

## Output

The script produces:
- **Probability estimates** for pre-industrial (1900), present, and future (2050) climates
- **Probability ratio**: How many times more likely the event is today vs 1900
- **Intensity change**: How much warmer (in °C) compared to pre-industrial
- **Plots**: Time series, probability distributions, model statistics

Example output:
```
Annual probabilities:
1900: 0.0 % (0.0 - 0.02 %)
2025: 8.15 % (2.50 - 28.23 %)
2050: 56.29 % (16.69 - 93.75 %)

Probability ratio: 2603.1 (129.4 - 25122.7)
Change in intensity: 1.9 °C (1.3 - 2.6)
```

## Repository Structure

```
├── distribution_generator_with_config.py  # Main analysis script
├── subroutines.py                         # Core functions
├── config.yaml                            # Configuration template
├── find_station.py                        # Station search helper
├── check_station_data.py                  # Data availability checker
├── input_data/                            # Global temperature data
├── model_mean/                            # CMIP6 multi-model mean coefficients
├── single_models/                         # CMIP6 single model coefficients
└── requirements.txt                       # Python dependencies
```

## Acknowledgments

- Original method and code by Mika Rantanen ([fmidev/cmip6-attribution](https://github.com/fmidev/cmip6-attribution))
- Norwegian adaptations by Amalie Skålevåg ([skalevag/cmip6-attribution](https://github.com/skalevag/cmip6-attribution))
- Weather data from [MET Norway Frost API](https://frost.met.no)

## License

See upstream repositories for license information.
