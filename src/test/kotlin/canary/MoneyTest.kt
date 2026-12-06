package canary

import kotlin.test.Test
import kotlin.test.assertEquals

class MoneyTest {
    @Test
    fun addsAmountsInTheSameCurrency() {
        assertEquals(Money(350, "ZAR"), Money(100, "ZAR") + Money(250, "ZAR"))
    }

    @Test
    fun printsTheAmountWithItsCurrency() {
        assertEquals("ZAR 12.05", Money(1205, "ZAR").toString())
    }
}
