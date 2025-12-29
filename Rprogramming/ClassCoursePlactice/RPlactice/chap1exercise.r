xl<-rnorm(1000,4,3)
xl 
print(xl)
mean(xl)
sd(xl)
hist(xl)
hist(xl, nclass=50)
help(xl)

par(mfrow=c(1,2)
hist(xl)
boxplot(xl)

#CARS dataset

cars
cars$speed
cars$dist
head(cars)
cor(cars$speed
, cars$dist)
cor(cars)

par(mfrow=c(1,3))
plot(cars$speed, cars$dist)