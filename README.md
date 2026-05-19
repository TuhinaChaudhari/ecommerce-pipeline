install.packages("dslabs")
library(dslabs)
data(movielens)
# View the structure of the dataset
str(movielens)

# Check the first few rows
head(movielens)

# Get a summary of the dataset
summary(movielens)

# Check the column names
colnames(movielens)
nrow(movielens)
ncol(movielens)
class(movielens$title)
str(movielens)
class(movielens$genres)
nlevels(movielens$genres)
x <- c(2, 43, 27, 96, 18)
min(x)
which.min(x)
max(x)
which.max(x)

library(dslabs)
data(olive)

# Scatter plot
plot(olive$palmitic, olive$palmitoleic, 
     xlab = "Percent Palmitic Acid", 
     ylab = "Percent Palmitoleic Acid",
     main = "Scatterplot of Palmitic vs. Palmitoleic Acid")

library(dslabs)
data(olive)

# Create a histogram of eicosenoic acid percentage
hist(olive$eicosenoic, 
     main = "Histogram of Eicosenoic Acid Percentage", 
     xlab = "Percent Eicosenoic Acid", 
     col = "lightblue", 
     border = "black")

summary(olive$eicosenoic)
library(dslabs)
data(olive)

# Boxplot of palmitic acid percentage by region
boxplot(palmitic ~ region, data = olive,
        main = "Palmitic Acid Percentage by Region",
        xlab = "Region",
        ylab = "Palmitic Acid Percentage",
        col = c("lightblue", "lightgreen", "lightpink"),
        border = "black")

#
library(dslabs)
data(heights)
options(digits = 3)  # Set output to 3 significant digits

# Compute the average height
avg_height <- mean(heights$height)

# Create a logical vector for individuals above average height
ind <- heights$height > avg_height

# Count the number of individuals above average height
sum(ind)

# Logical vector for individuals above average height and female
ind <- heights$height > avg_height & heights$sex == "Female"

# Count the number of individuals who meet both conditions
sum(ind)

# Compute the proportion of females
prop_female <- mean(heights$sex == "Female")

# Print the result
prop_female

min_height <- min(heights$height)

# Print the result
min_height

# Find the minimum height
min_height <- min(heights$height)

# Find the index of the first individual with the minimum height
index_min <- match(min_height, heights$height)

# Print the result
index_min

# Find the minimum height
min_height <- min(heights$height)

# Find the index of the first individual with the minimum height
index_min <- match(min_height, heights$height)

# Subset the sex column using the index
sex_min <- heights$sex[index_min]

# Print the result
sex_min
#############
# Find the maximum height
max_height <- max(heights$height)

# Print the result
max_height
##

library(dslabs)
data(heights)

# Find the minimum and maximum height
min_height <- min(heights$height)
max_height <- max(heights$height)

# Create a sequence of integers between min and max height
x <- ceiling(min_height):floor(max_height)

# Print the result
x

library(dslabs)
data(heights)

# Define the integer sequence between min and max heights
x <- 50:82

# Count how many integers in x are NOT in heights$height
missing_count <- sum(!(x %in% heights$height))

# Print the result
missing_count

library(dslabs)
data(heights)

# Create a new column with heights in cm
heights2 <- heights
heights2$ht_cm <- heights2$height * 2.54

# Get the height in cm of the 18th individual
heights2$ht_cm[18]

library(dslabs)
data(heights)

# Convert heights to centimeters
heights$ht_cm <- heights$height * 2.54

# Calculate the mean height in cm
mean_height_cm <- mean(heights$ht_cm)

# Print the result
mean_height_cm


library(dslabs)
data(heights)

# Convert heights to centimeters
heights2 <- heights
heights2$ht_cm <- heights2$height * 2.54

# Filter only female individuals
females <- subset(heights2, sex == "Female")

# Count the number of females
num_females <- nrow(females)

# Print the result
num_females

library(dslabs)
data(heights)

# Convert heights to centimeters
heights2 <- heights
heights2$ht_cm <- heights2$height * 2.54

# Filter only female individuals
females <- subset(heights2, sex == "Female")

# Calculate mean height of females
mean_female_height <- mean(females$ht_cm)

# Print the result
mean_female_height

###murdersdataset###
library(dslabs)
data(murders)

index <- which(murders$state == "Massachusetts")
print(index)

sum(ifelse(heights$sex == "Female", 1, 2))
mean(ifelse(heights$height > 72, heights$height, 0))
inches_to_ft <- function(x) {
  return(x / 12)
}
inches_to_ft(144)
sum(heights$height < 60)




