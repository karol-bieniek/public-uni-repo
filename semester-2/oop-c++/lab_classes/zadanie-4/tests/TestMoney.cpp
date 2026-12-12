#include "gtest/gtest.h"
#include "../include/Money.hpp"



TEST(Money, PositiveNormalization) {
    Money money(1, 150);
    EXPECT_EQ(money.getZl(), 2);
    EXPECT_EQ(money.getGr(), 50);
}

TEST(Money, NegativeGrNormalization) {
    Money money(1, -50);
    EXPECT_EQ(money.getZl(), 0);
    EXPECT_EQ(money.getGr(), 50);
}

TEST(Money, ZeroNormalization) {
    Money money(5, 75);
    EXPECT_EQ(money.getZl(), 5);
    EXPECT_EQ(money.getGr(), 75);
}


TEST(Money, AdditionAssignment) {
    Money money1(2, 30);
    Money money2(1, 80);
    money1 += money2;
    EXPECT_EQ(money1, Money(4, 10));
}

TEST(Money, SubtractionAssignment) {
    Money money1(5, 20);
    Money money2(2, 50);
    money1 -= money2;
    EXPECT_EQ(money1, Money(2, 70));
}


TEST(Money, AdditionOperator) {
    Money money1(3, 90);
    Money money2(0, 20);
    Money money3 = money1 + money2;
    EXPECT_EQ(money3, Money(4, 10));
}

TEST(Money, SubtractionOperator) {
    Money money1(4, 5);
    Money money2(1, 10);
    Money money3 = money1 - money2;
    EXPECT_EQ(money3, Money(2, 95));
}


TEST(Money, MultiplyLeft) {
    Money money1(2, 50);
    Money money2 = 3 * money1;
    EXPECT_EQ(money2, Money(7, 50));
}

TEST(Money, MultiplyRight) {
    Money money1(1, 20);
    Money money2 = money1 * 4;
    EXPECT_EQ(money2, Money(4, 80));
}


TEST(Money, Equality) {
    EXPECT_TRUE(Money(2, 0) == Money(2, 0));
    EXPECT_FALSE(Money(2, 0) == Money(1, 99));
}

TEST(Money, ToDouble) {
    Money money(3, 75);
    EXPECT_DOUBLE_EQ(moneyoperation::toDouble(money), 3.75);
}
