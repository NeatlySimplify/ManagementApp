select BankAccount {
    bank_name,
    account_name,
    type_tag,
    balance,
    notes,
    ignore_on_totals,
} filter .id = <uuid>$bank_account
