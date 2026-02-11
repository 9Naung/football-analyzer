# Football Analyzer

class FootballAnalyzer:
    def __init__(self, matches):
        self.matches = matches

    def analyze_results(self):
        results = {}
        for match in self.matches:
            teams = match['teams']
            score = match['score']
            results[teams] = score
        return results

    def get_team_stats(self, team):
        stats = {'wins': 0, 'losses': 0, 'draws': 0}
        for match in self.matches:
            if team in match['teams']:
                if match['score'][team] > match['score'][list(set(match['teams']) - {team})[0]]:
                    stats['wins'] += 1
                elif match['score'][team] < match['score'][list(set(match['teams']) - {team})[0]]:
                    stats['losses'] += 1
                else:
                    stats['draws'] += 1
        return stats

# Example usage:
# matches = [
#     {'teams': ['Team A', 'Team B'], 'score': {'Team A': 1, 'Team B': 2}},
#     {'teams': ['Team A', 'Team C'], 'score': {'Team A': 3, 'Team C': 3}},
# ]
# analyzer = FootballAnalyzer(matches)
# print(analyzer.analyze_results())
# print(analyzer.get_team_stats('Team A'))
