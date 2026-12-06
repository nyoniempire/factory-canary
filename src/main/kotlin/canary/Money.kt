package canary

/** An amount of money in the smallest unit of its currency (cents for ZAR). */
data class Money(val cents: Long, val currency: String) {
    operator fun plus(other: Money): Money = Money(cents + other.cents, currency)

    override fun toString(): String = "%s %d.%02d".format(currency, cents / 100, Math.abs(cents % 100))
}
