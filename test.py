#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(__file__))

from main import get_movie_recommendations

# Test the recommendation function
print("Testing Divya movie recommendation system...")

# Test with a known movie
result = get_movie_recommendations('avatar')
if result:
    print(f"✅ Success! Found {len(result)} recommendations for 'avatar'")
    print("Top 3 recommendations:", result[:3])
else:
    print("❌ Failed to get recommendations")

# Test with a non-existent movie
result2 = get_movie_recommendations('nonexistentmovie12345')
if result2 is None:
    print("✅ Correctly handled non-existent movie")
else:
    print("❌ Should have returned None for non-existent movie")

print("Test completed!")