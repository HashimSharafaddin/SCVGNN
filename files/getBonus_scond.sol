pragma solidity ^0.4.19;

contract VulnerableBonus {
    mapping(address => uint) public Reward;
    mapping(address => bool) public Bonus;

    function getBonus(address recipient) public {
        require(!Bonus[recipient]);
        Reward[recipient] += 100;
        withdraw(recipient);
        Bonus[recipient] = true;
    }

    function withdraw(address recipient) public {
        uint amount = Reward[recipient];
        Reward[recipient] = 0;
        recipient.call.value(amount)();
    }
}
