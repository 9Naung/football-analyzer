# Football Match Analyzer

This example demonstrates how to use the Football Match Analyzer for analyzing match data.

## Installation
To get started, make sure you have the necessary packages installed:

```bash
pip install football-analyzer
```

## Usage Example
Here’s a comprehensive usage example:

```python
from football_analyzer import MatchAnalyzer

# Initialize the analyzer with match data
match_data = {
    'home_team': 'Team A',
    'away_team': 'Team B',
    'scores': [2, 1],  # Home score, Away score
    'date': '2026-02-11',
}

analyzer = MatchAnalyzer(data=match_data)

# Analyze the match
result = analyzer.analyze()

# Print results
print('Match Analysis Result:')
print(f'Home Team: {result.home_team}')
print(f'Away Team: {result.away_team}')
print(f'Score: {result.score}')
print(f'Winner: {result.winner}')
```

## Additional Features
- Get detailed statistics of the match.
- Analyze player performances.
- Visualize match data with graphs.

Make sure to check out the [documentation](https://github.com/9Naung/football-analyzer) for more detailed examples and usage descriptions!