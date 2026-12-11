# Lab Report — Chapter 12: K-Nearest Neighbors

*Complete both sections and commit this file with your code.*

## Test Results
PART 1: Features and distance
New fruit features (size, redness): [7, 5]
Distance to first training fruit [5, 2]: 3.61
3 nearest neighbors:
  features=[6, 4] label=orange
  features=[7, 3] label=orange
  features=[6, 3] label=orange
Predicted label for new fruit: orange

PART 2a: Failure mode -- the wrong k

k= 1 -> dog
k= 3 -> cat
k=15 -> dog

PART 2b: Failure mode -- unscaled features

Raw features prediction: junk
Normalized features prediction: healthy
PART 3: Same neighbors, different question -- regression
  classify(neighbors)       -> orange
  predict_rating(neighbors) -> 3.33
Predicted rating for Frank on 'Up': 4.67
## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**
   - K-nearest neighbors is a method that makes predictions by looking at the most similar examples around something new. For example, if I move into a new neighborhood and want to know what kind of restaurants are popular, I could look at the restaurants nearby and see what types of food they serve. The closest and most similar restaurants help me make a prediction. In programming, the algorithm works the same way by comparing features and finding the closest neighbors. The value of k determines how many neighbors are considered when making a prediction.
2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**
Neither classmate is necessarily doing something wrong, but both choices have disadvantages. When k = 1, the algorithm only looks at the closest neighbor. This can cause an incorrect prediction if that neighbor is an outlier or has a wrong label. When k = 15, the algorithm considers too many neighbors, including examples that may not be similar to the test point. This can allow the majority class to overpower the closer examples. Choosing a reasonable value of k, such as k = 3, can provide a better balance between these problems.
3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**
A person's viewing history can become a list of features by recording information about the movies and shows they watch and how they rate them. For example, someone might rate action movies, comedy movies, and animated movies differently. These ratings can be represented as numbers in a list. The recommendation system compares that list with other users' viewing histories to find people with similar interests. It can then use those similar users' ratings to predict whether the person might enjoy a movie they have not watched yet.
