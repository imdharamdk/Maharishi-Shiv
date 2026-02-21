package com.shiv.schoolcommerce

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

enum class Tab { Shop, Fees, Staff }

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { SchoolCommerceApp() }
    }
}

@Composable
fun SchoolCommerceApp() {
    var selected by remember { mutableStateOf(Tab.Shop) }
    MaterialTheme {
        Scaffold(
            bottomBar = {
                NavigationBar {
                    Tab.entries.forEach {
                        NavigationBarItem(
                            selected = selected == it,
                            onClick = { selected = it },
                            label = { Text(it.name) },
                            icon = {}
                        )
                    }
                }
            }
        ) { padding ->
            when (selected) {
                Tab.Shop -> ShopScreen(Modifier.padding(padding))
                Tab.Fees -> FeeScreen(Modifier.padding(padding))
                Tab.Staff -> StaffScreen(Modifier.padding(padding))
            }
        }
    }
}

@Composable
fun ShopScreen(modifier: Modifier = Modifier) {
    Column(modifier = modifier.fillMaxSize().padding(20.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Text("Storefront", style = MaterialTheme.typography.headlineSmall)
        Text("• Uniform Set - $45")
        Text("• Math Workbook - $12.5")
        Text("• Annual Day Ticket - $20")
        Button(onClick = {}) { Text("Checkout (Card / Wallet / Bank Transfer)") }
    }
}

@Composable
fun FeeScreen(modifier: Modifier = Modifier) {
    Column(modifier = modifier.fillMaxSize().padding(20.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Text("Fee Payment", style = MaterialTheme.typography.headlineSmall)
        Text("Outstanding: $380")
        Button(onClick = {}) { Text("Pay by Card") }
        Button(onClick = {}) { Text("Pay by Mobile Wallet") }
        Button(onClick = {}) { Text("Pay by Bank Transfer") }
    }
}

@Composable
fun StaffScreen(modifier: Modifier = Modifier) {
    Column(modifier = modifier.fillMaxSize().padding(20.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Text("Staff Dashboard", style = MaterialTheme.typography.headlineSmall)
        Text("Attendance module: ready for API integration")
        Text("Grades module: ready for API integration")
    }
}
